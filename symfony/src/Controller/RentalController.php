<?php

namespace App\Controller;

use App\Entity\Car;
use App\Entity\Client;
use App\Entity\Rental;
use Doctrine\ORM\EntityManagerInterface;
use Symfony\Bundle\FrameworkBundle\Controller\AbstractController;
use Symfony\Component\HttpFoundation\JsonResponse;
use Symfony\Component\HttpFoundation\Request;
use Symfony\Component\HttpFoundation\Response;
use Symfony\Component\Routing\Annotation\Route;

#[Route('/rentals')]
class RentalController extends AbstractController
{
    #[Route('', methods: ['GET'])]
    public function index(Request $request, EntityManagerInterface $em): JsonResponse
    {
        $repository = $em->getRepository(Rental::class);
        $criteria = [];

        if ($request->query->has('id')) {
            $criteria['id'] = $request->query->get('id');
        }
        if ($request->query->has('car_id')) {
            $criteria['car'] = $request->query->get('car_id');
        }
        if ($request->query->has('client_id')) {
            $criteria['client'] = $request->query->get('client_id');
        }
        if ($request->query->has('total_price')) {
            $criteria['total_price'] = $request->query->get('total_price');
        }
        if ($request->query->has('status')) {
            $criteria['status'] = $request->query->get('status');
        }

        $page = max(1, (int) $request->query->get('page', 1));
        $itemsPerPage = max(1, (int) $request->query->get('itemsPerPage', $request->query->get('per_page', 10)));
        $offset = ($page - 1) * $itemsPerPage;

        $totalItems = $repository->count($criteria);
        $rentals = $repository->findBy($criteria, null, $itemsPerPage, $offset);

        $data = array_map(fn($r) => [
            'id' => $r->getId(),
            'car_id' => $r->getCar()?->getId(),
            'client_id' => $r->getClient()?->getId(),
            'start_date' => $r->getStartDate()?->format('Y-m-d H:i:s'),
            'end_date' => $r->getEndDate()?->format('Y-m-d H:i:s'),
            'total_price' => $r->getTotalPrice(),
            'status' => $r->getStatus(),
        ], $rentals);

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
        $rental = $em->getRepository(Rental::class)->find($id);
        if (!$rental) return $this->json(['error' => 'Not found'], Response::HTTP_NOT_FOUND);

        return $this->json([
            'id' => $rental->getId(),
            'car_id' => $rental->getCar()?->getId(),
            'client_id' => $rental->getClient()?->getId(),
            'start_date' => $rental->getStartDate()?->format('Y-m-d H:i:s'),
            'end_date' => $rental->getEndDate()?->format('Y-m-d H:i:s'),
            'total_price' => $rental->getTotalPrice(),
            'status' => $rental->getStatus(),
        ], Response::HTTP_OK);
    }

    #[Route('', methods: ['POST'])]
    public function store(Request $request, EntityManagerInterface $em): JsonResponse
    {
        $data = json_decode($request->getContent(), true);
        $car = $em->getRepository(Car::class)->find($data['car_id'] ?? 0);
        $client = $em->getRepository(Client::class)->find($data['client_id'] ?? 0);

        if (!$car || !$client) return $this->json(['error' => 'Car or Client not found'], Response::HTTP_BAD_REQUEST);

        $rental = new Rental();
        $rental->setCar($car);
        $rental->setClient($client);
        $rental->setStartDate(new \DateTime($data['start_date'] ?? 'now'));
        $rental->setEndDate(new \DateTime($data['end_date'] ?? '+1 day'));
        $rental->setTotalPrice($data['total_price'] ?? '100.00');
        $rental->setStatus($data['status'] ?? 'active');

        $em->persist($rental);
        $em->flush();
        return $this->json(['id' => $rental->getId(), 'total_price' => $rental->getTotalPrice()], Response::HTTP_CREATED);
    }

    #[Route('/{id}', methods: ['PUT', 'PATCH'])]
    public function update(int $id, Request $request, EntityManagerInterface $em): JsonResponse
    {
        $rental = $em->getRepository(Rental::class)->find($id);
        if (!$rental) return $this->json(['error' => 'Not found'], Response::HTTP_NOT_FOUND);

        $data = json_decode($request->getContent(), true);
        if (!is_array($data)) return $this->json(['error' => 'Invalid data'], Response::HTTP_BAD_REQUEST);

        if (array_key_exists('car_id', $data)) {
            $car = $em->getRepository(Car::class)->find($data['car_id']);
            if (!$car) return $this->json(['error' => 'Car not found'], Response::HTTP_BAD_REQUEST);
            $rental->setCar($car);
        }

        if (array_key_exists('client_id', $data)) {
            $client = $em->getRepository(Client::class)->find($data['client_id']);
            if (!$client) return $this->json(['error' => 'Client not found'], Response::HTTP_BAD_REQUEST);
            $rental->setClient($client);
        }

        foreach (['start_date' => 'setStartDate', 'end_date' => 'setEndDate'] as $field => $setter) {
            if (array_key_exists($field, $data)) {
                if (!is_string($data[$field])) return $this->json(['error' => "Invalid {$field}"], Response::HTTP_BAD_REQUEST);
                try {
                    $rental->$setter(new \DateTime($data[$field]));
                } catch (\Throwable) {
                    return $this->json(['error' => "Invalid {$field}"], Response::HTTP_BAD_REQUEST);
                }
            }
        }

        if (array_key_exists('total_price', $data)) {
            if (!is_numeric($data['total_price'])) return $this->json(['error' => 'Invalid total_price'], Response::HTTP_BAD_REQUEST);
            $rental->setTotalPrice((string) $data['total_price']);
        }

        if (array_key_exists('status', $data)) {
            if (!is_string($data['status']) || trim($data['status']) === '') {
                return $this->json(['error' => 'Invalid status'], Response::HTTP_BAD_REQUEST);
            }
            $rental->setStatus($data['status']);
        }

        $em->flush();

        return $this->json([
            'id' => $rental->getId(),
            'car_id' => $rental->getCar()?->getId(),
            'client_id' => $rental->getClient()?->getId(),
            'start_date' => $rental->getStartDate()?->format('Y-m-d H:i:s'),
            'end_date' => $rental->getEndDate()?->format('Y-m-d H:i:s'),
            'total_price' => $rental->getTotalPrice(),
            'status' => $rental->getStatus(),
        ], Response::HTTP_OK);
    }

    #[Route('/{id}', methods: ['DELETE'])]
    public function destroy(int $id, EntityManagerInterface $em): JsonResponse
    {
        $rental = $em->getRepository(Rental::class)->find($id);
        if (!$rental) return $this->json(['error' => 'Not found'], Response::HTTP_NOT_FOUND);
        $em->remove($rental);
        $em->flush();
        return $this->json(['message' => 'Deleted'], Response::HTTP_OK);
    }
}
