<?php
use App\Http\Controllers\AuthController;
use App\Http\Controllers\CarController;
use App\Http\Controllers\CategoryController;
use App\Http\Controllers\ClientController;
use App\Http\Controllers\RentalController;
use App\Http\Controllers\PaymentController;
use Illuminate\Support\Facades\Route;

Route::post('/register', [AuthController::class, 'register']);
Route::post('/login', [AuthController::class, 'login']);

Route::middleware('auth:api')->group(function () {
    Route::get('/me', [AuthController::class, 'me']);

    Route::middleware('role:client,manager,admin')->group(function () {
        Route::get('/cars', [CarController::class, 'index']);
        Route::get('/cars/{id}', [CarController::class, 'show']);
        Route::get('/categories', [CategoryController::class, 'index']);
        Route::get('/categories/{id}', [CategoryController::class, 'show']);
        Route::get('/clients', [ClientController::class, 'index']);
        Route::get('/clients/{id}', [ClientController::class, 'show']);
        Route::get('/rentals', [RentalController::class, 'index']);
        Route::get('/rentals/{id}', [RentalController::class, 'show']);
        Route::get('/payments', [PaymentController::class, 'index']);
        Route::get('/payments/{id}', [PaymentController::class, 'show']);
    });

    Route::middleware('role:manager,admin')->group(function () {
        Route::post('/cars', [CarController::class, 'store']);
        Route::put('/cars/{id}', [CarController::class, 'update']);

        Route::post('/categories', [CategoryController::class, 'store']);
        Route::put('/categories/{id}', [CategoryController::class, 'update']);

        Route::post('/clients', [ClientController::class, 'store']);
        Route::put('/clients/{id}', [ClientController::class, 'update']);

        Route::post('/rentals', [RentalController::class, 'store']);
        Route::put('/rentals/{id}', [RentalController::class, 'update']);

        Route::post('/payments', [PaymentController::class, 'store']);
        Route::put('/payments/{id}', [PaymentController::class, 'update']);
    });

    Route::middleware('role:admin')->group(function () {
        Route::delete('/cars/{id}', [CarController::class, 'destroy']);
        Route::delete('/categories/{id}', [CategoryController::class, 'destroy']);
        Route::delete('/clients/{id}', [ClientController::class, 'destroy']);
        Route::delete('/rentals/{id}', [RentalController::class, 'destroy']);
        Route::delete('/payments/{id}', [PaymentController::class, 'destroy']);
    });
});
