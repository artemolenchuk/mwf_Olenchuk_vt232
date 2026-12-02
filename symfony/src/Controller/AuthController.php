<?php

namespace App\Controller;

use App\Entity\User;
use Doctrine\ORM\EntityManagerInterface;
use Symfony\Bundle\FrameworkBundle\Controller\AbstractController;
use Symfony\Component\HttpFoundation\JsonResponse;
use Symfony\Component\HttpFoundation\Request;
use Symfony\Component\HttpFoundation\Response;
use Symfony\Component\PasswordHasher\Hasher\UserPasswordHasherInterface;
use Symfony\Component\Routing\Annotation\Route;

class AuthController extends AbstractController
{
    #[Route('/register', methods: ['POST'])]
    public function register(
        Request $request,
        UserPasswordHasherInterface $passwordHasher,
        EntityManagerInterface $em
    ): JsonResponse {
        $data = json_decode($request->getContent(), true);

        if (
            !is_array($data)
            || !isset($data['email'], $data['password'])
            || !is_string($data['email'])
            || !filter_var($data['email'], FILTER_VALIDATE_EMAIL)
            || !is_string($data['password'])
            || strlen($data['password']) < 6
        ) {
            return $this->json(['error' => 'Invalid data'], Response::HTTP_BAD_REQUEST);
        }

        if ($em->getRepository(User::class)->findOneBy(['email' => $data['email']])) {
            return $this->json(['error' => 'Email already registered'], Response::HTTP_CONFLICT);
        }

        $user = new User();
        $user->setEmail($data['email']);
        $user->setPassword($passwordHasher->hashPassword($user, $data['password']));

        $user->setRoles(['ROLE_CLIENT']);

        $em->persist($user);
        $em->flush();

        return $this->json([
            'message' => 'User registered successfully',
            'email' => $user->getEmail(),
            'roles' => $user->getRoles()
        ], Response::HTTP_CREATED);
    }
}
