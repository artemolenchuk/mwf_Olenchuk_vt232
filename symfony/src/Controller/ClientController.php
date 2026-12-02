<?php

namespace App\Controller;

use App\Entity\Client;
use Doctrine\ORM\EntityManagerInterface;
use Symfony\Bundle\FrameworkBundle\Controller\AbstractController;
use Symfony\Component\HttpFoundation\JsonResponse;
use Symfony\Component\HttpFoundation\Request;
use Symfony\Component\HttpFoundation\Response;
use Symfony\Component\Routing\Annotation\Route;

#[Route('/clients')]
class ClientController extends AbstractController
{
    #[Route('', methods: ['GET'])]
    public function index(Request $request, EntityManagerInterface $em): JsonResponse
    {
        $repository = $em->getRepository(Client::class);
        $criteria = [];

        if ($request->query->has('id')) {
            $criteria['id'] = $request->query->get('id');
        }
        if ($request->query->has('full_name')) {
            $criteria['fullName'] = $request->query->get('full_name');
        }
        if ($request->query->has('phone')) {
            $criteria['phone'] = $request->query->get('phone');
        }
        if ($request->query->has('driver_license')) {
            $criteria['driverLicense'] = $request->query->get('driver_license');
        }

        $page = max(1, (int) $request->query->get('page', 1));
        $itemsPerPage = max(1, (int) $request->query->get('itemsPerPage', $request->query->get('per_page', 10)));
        $offset = ($page - 1) * $itemsPerPage;

        $totalItems = $repository->count($criteria);
        $clients = $repository->findBy($criteria, null, $itemsPerPage, $offset);

        $data = array_map(fn($c) => [
            'id' => $c->getId(),
            'full_name' => $c->getFullName(),
            'phone' => $c->getPhone(),
            'driver_license' => $c->getDriverLicense(),
        ], $clients);

        return $this->json([
            'data' => $data,
            'total' => $totalItems,
            'page' => $page,
            'itemsPerPage' => $itemsPerPage,
            'last_page' => (int) ceil($totalItems / $itemsPerPage)
        ], Response::HTTP_OK);
    }

    #[Route('/{id}', methods: ['GET'])]
    public function show(int $id, EntityManagerInterface $em): JsonResponse
    {
        $client = $em->getRepository(Client::class)->find($id);
        if (!$client) return $this->json(['error' => 'Not found'], Response::HTTP_NOT_FOUND);

        return $this->json([
            'id' => $client->getId(),
            'full_name' => $client->getFullName(),
            'phone' => $client->getPhone(),
            'driver_license' => $client->getDriverLicense(),
        ], Response::HTTP_OK);
    }

    #[Route('', methods: ['POST'])]
    public function store(Request $request, EntityManagerInterface $em): JsonResponse
    {
        $data = json_decode($request->getContent(), true);
        $client = new Client();
        $client->setFullName($data['full_name'] ?? '');
        $client->setPhone($data['phone'] ?? '');
        $client->setDriverLicense($data['driver_license'] ?? '');

        $em->persist($client);
        $em->flush();
        return $this->json(['id' => $client->getId(), 'full_name' => $client->getFullName()], Response::HTTP_CREATED);
    }

    #[Route('/{id}', methods: ['PUT', 'PATCH'])]
    public function update(int $id, Request $request, EntityManagerInterface $em): JsonResponse
    {
        $client = $em->getRepository(Client::class)->find($id);
        if (!$client) return $this->json(['error' => 'Not found'], Response::HTTP_NOT_FOUND);

        $data = json_decode($request->getContent(), true);
        if (!is_array($data)) return $this->json(['error' => 'Invalid data'], Response::HTTP_BAD_REQUEST);

        foreach (['full_name' => 'setFullName', 'phone' => 'setPhone', 'driver_license' => 'setDriverLicense'] as $field => $setter) {
            if (array_key_exists($field, $data)) {
                if (!is_string($data[$field]) || trim($data[$field]) === '') {
                    return $this->json(['error' => "Invalid {$field}"], Response::HTTP_BAD_REQUEST);
                }
                $client->$setter($data[$field]);
            }
        }

        $em->flush();

        return $this->json([
            'id' => $client->getId(),
            'full_name' => $client->getFullName(),
            'phone' => $client->getPhone(),
            'driver_license' => $client->getDriverLicense(),
        ], Response::HTTP_OK);
    }

    #[Route('/{id}', methods: ['DELETE'])]
    public function destroy(int $id, EntityManagerInterface $em): JsonResponse
    {
        $client = $em->getRepository(Client::class)->find($id);
        if (!$client) return $this->json(['error' => 'Not found'], Response::HTTP_NOT_FOUND);
        $em->remove($client);
        $em->flush();
        return $this->json(['message' => 'Deleted'], Response::HTTP_OK);
    }
}
