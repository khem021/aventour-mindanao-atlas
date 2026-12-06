# Deploying AvenTour to Vercel

AvenTour is a plain PHP 8 application with a MySQL database. Vercel runs it as
a container on its Functions runtime, which it supports through
[its PHP + Docker guide](https://vercel.com/kb/guide/deploy-php-on-vercel-with-docker).
Nothing about running the project locally changes: XAMPP still serves it from
`c:\xampp\htdocs\AdvenTour`, unchanged.

## What is here

| File | Why |
|---|---|
| `../Dockerfile.vercel` | FrankenPHP (PHP 8.4 + Caddy, one process) with `pdo_mysql`. No Composer stage — the project has no dependencies. |
| `Caddyfile` | Replaces both `.htaccess` files: document root `public/`, front-controller rewrite, security headers, long cache on `/assets/*`. |
| `../vercel.json` | Points the Container preset at `Dockerfile.vercel` and rewrites every path to it. |
| `config.production.php` | Copied into `config/config.local.php` inside the image. Reads credentials from the environment, so no secret is ever in the repo or in the image. |
| `../.dockerignore` | Keeps `database/` (17 MB of generated CSVs) and `storage/` out of the image. |

## Before the first deploy

### 1. A MySQL the container can reach

Vercel hosts no database. Any MySQL-compatible service works — TiDB Cloud,
Aiven, Clever Cloud, or MySQL on a VPS. The corpus is small: roughly 100,000
visit rows, 55,654 visitors and the rollups, well inside every free tier.

Load it once from your own machine, in this order:

```bash
mysql -h <host> -P <port> -u <user> -p                < database/schema.sql
mysql -h <host> -P <port> -u <user> -p aventour       < database/registry.sql
mysql -h <host> -P <port> -u <user> -p --local-infile=1 aventour < database/load.sql
mysql -h <host> -P <port> -u <user> -p aventour       < database/rollups.sql
mysql -h <host> -P <port> -u <user> -p aventour       < database/images.sql
mysql -h <host> -P <port> -u <user> -p aventour       < database/queries/verify.sql
```

`verify.sql` must report zero on all 21 integrity checks before you deploy.

Three things to watch on a hosted MySQL rather than local MariaDB:

- `schema.sql` declares `FULLTEXT KEY ft_dest (name, summary)` on
  `destinations`. Nothing in the application uses `MATCH ... AGAINST` -- the
  explorer filters client-side over an index it already has -- so on a host
  that does not support full-text indexes (TiDB among them) drop that one line
  and everything else loads unchanged:

  ```bash
  sed '/FULLTEXT KEY ft_dest/d' database/schema.sql | mysql -h <host> -P <port> -u <user> -p
  ```


- `load.sql` uses `LOAD DATA LOCAL INFILE`, which many managed hosts disable.
  If it is refused, run `python -I database/seeder/csv_to_inserts.py` and load
  `database/load_inserts.sql` instead: the same 326,784 rows as batched
  INSERTs, about 22 MB of SQL, needing no server-side permission. Slower, but
  it is a one-time import.
- `rollups.sql` contains a deliberate two-pass `UPDATE ... JOIN` because
  MariaDB will not correlate a derived table with the outer query. It is valid
  on MySQL 8 too, so it needs no change — but re-run `verify.sql` and confirm
  `corpus_headline.mean_gap_days` is not NULL.

### 2. Environment variables

Set these in Vercel (Settings → Environment Variables, or `vercel env add`):

| Variable | Value |
|---|---|
| `APP_KEY` | 32 random bytes as hex. Generate: `php -r "echo bin2hex(random_bytes(32));"` |
| `DB_HOST` | your MySQL host |
| `DB_PORT` | `3306`, or `4000` on TiDB Cloud |
| `DB_NAME` | `aventour` |
| `DB_USER` | a user with SELECT plus INSERT on `submissions` — nothing else writes |
| `DB_PASS` | that user's password |
| `DB_SSL_CA` | `/etc/ssl/certs/ca-certificates.crt` if the host requires TLS (TiDB Cloud and Aiven do) |

`APP_KEY` is not optional. It signs the session cookie; without it the app
falls back to a weak derived key and says so in the log.

### 3. Deploy

```bash
vercel link
vercel project update --framework container --yes   # only if a framework was auto-detected
vercel dev --local                                  # optional: run the container locally first
vercel --prod
```

## The one code change deployment required

A Vercel container's filesystem is not durable and is not shared between
instances, so PHP's file-backed session cannot be relied on: a CSRF token
written while handling the POST may be gone by the time the redirect comes
back, and `/submit` would fail intermittently with "your session expired".

`app/Core/Session.php` therefore has two drivers. `native` is PHP's own
session and is still the default, for XAMPP. `cookie` keeps the whole payload
— the CSRF token, flash messages, and the old input a failed form is redrawn
from — in one HMAC-signed cookie, which needs no shared store at all. Nothing
secret goes in it, and the signature means the client cannot forge one.

`config.production.php` selects `cookie`. Both drivers were tested end to end:
token issued, POST accepted, flash surviving one redirect and then consumed,
a tampered token rejected with 419, and an oversized form submission dropping
only its old input rather than emitting a cookie the browser would refuse.

## What to expect once it is live

- **Cold starts.** Instances scale to zero when idle. The first request after
  a quiet spell pays container start-up.
- **Latency.** `/insights` answers in about 133 ms against local MySQL. Over
  the network to a hosted database, expect noticeably more; the page reads
  only materialised rollups, so it is round trips rather than row counts.
- **Logs last one hour** on the Hobby plan. `php://stderr` is where they go.
- **Hobby is non-commercial** and *pauses the project* on overage rather than
  throttling it.
- **Nothing writes to disk.** Submissions go to MySQL; the photographs are
  static files baked into the image.

## If you would rather not

Railway and Render run this same `Dockerfile.vercel` with a MySQL service
beside it, which removes the cross-network database hop and the pause-on-
overage behaviour. A shared PHP host (Hostinger and similar) runs the project
with no container at all — point the vhost at `public/`, keep the `native`
session driver, and the two `.htaccess` files do their original job.
