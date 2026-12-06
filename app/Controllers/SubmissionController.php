<?php
declare(strict_types=1);

namespace App\Controllers;

use App\Core\Request;
use App\Core\Session;
use App\Core\View;
use App\Models\Region;
use App\Models\Submission;

final class SubmissionController
{
    public function form(Request $request, array $params = []): void
    {
        View::render('submit/form', [
            'title'   => 'Submit a Hidden Gem - AvenTour',
            'regions' => Region::all(),
            'units'   => Region::unitsByRegion(),
            'pending' => Submission::pendingCount(),
        ], 'layout/public');
    }

    public function store(Request $request, array $params = []): void
    {
        [$clean, $errors] = Submission::validate($request->post);

        if ($errors !== []) {
            Session::flashInput($request->post, $errors);
            Session::flash('error', 'Have another look at the highlighted fields.');
            back('/submit');
        }

        Submission::create($clean);
        Session::flash(
            'success',
            'Thank you. "' . $clean['name'] . '" is logged as PENDING. Nothing goes into the atlas '
            . 'until somebody with local knowledge has checked it, so you will not see it on the map yet.'
        );
        redirect('/submit');
    }
}
