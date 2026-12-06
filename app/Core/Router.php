<?php
declare(strict_types=1);

namespace App\Core;

/**
 * Small pattern router. AvenTour is a public read-mostly atlas: there are no
 * accounts and no roles, so the only gate here is the CSRF check on
 * state-changing methods (the one POST route is the submit-a-gem form).
 */
final class Router
{
    /** @var array<int,array{method:string,regex:string,keys:string[],handler:array}> */
    private array $routes = [];

    public function get(string $path, array $handler): void
    {
        $this->add('GET', $path, $handler);
    }

    public function post(string $path, array $handler): void
    {
        $this->add('POST', $path, $handler);
    }

    private function add(string $method, string $path, array $handler): void
    {
        $keys  = [];
        $regex = preg_replace_callback('#\{(\w+)\}#', function (array $m) use (&$keys): string {
            $keys[] = $m[1];
            return '([^/]+)';
        }, $path);
        $this->routes[] = [
            'method'  => $method,
            'regex'   => '#^' . $regex . '$#',
            'keys'    => $keys,
            'handler' => $handler,
        ];
    }

    public function dispatch(Request $request): void
    {
        $pathMatched = false;
        foreach ($this->routes as $route) {
            if (!preg_match($route['regex'], $request->path, $m)) {
                continue;
            }
            $pathMatched = true;
            if ($route['method'] !== $request->method) {
                continue;
            }
            Csrf::check($request);

            $params = [];
            foreach ($route['keys'] as $i => $key) {
                $params[$key] = $m[$i + 1];
            }
            [$class, $action] = $route['handler'];
            $controller = new $class();
            $controller->$action($request, $params);
            return;
        }
        throw new HttpException($pathMatched ? 405 : 404);
    }
}
