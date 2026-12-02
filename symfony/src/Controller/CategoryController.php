<?php

namespace App\Controller;

use App\Entity\Category;
use Doctrine\ORM\EntityManagerInterface;
use Symfony\Bundle\FrameworkBundle\Controller\AbstractController;
use Symfony\Component\HttpFoundation\JsonResponse;
use Symfony\Component\HttpFoundation\Request;
use Symfony\Component\HttpFoundation\Response;
use Symfony\Component\Routing\Annotation\Route;

#[Route('/categories')]
class CategoryController extends AbstractController
{
    #[Route('', methods: ['GET'])]
    public function index(Request $request, EntityManagerInterface $em): JsonResponse
    {
        $repository = $em->getRepository(Category::class);
        $criteria = [];

        if ($request->query->has('id')) {
            $criteria['id'] = $request->query->get('id');
        }
        if ($request->query->has('name')) {
            $criteria['name'] = $request->query->get('name');
        }

        $page = max(1, (int) $request->query->get('page', 1));
        $itemsPerPage = max(1, (int) $request->query->get('itemsPerPage', $request->query->get('per_page', 10)));
        $offset = ($page - 1) * $itemsPerPage;

        $totalItems = $repository->count($criteria);
        $categories = $repository->findBy($criteria, null, $itemsPerPage, $offset);

        $data = array_map(fn($c) => ['id' => $c->getId(), 'name' => $c->getName()], $categories);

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
        $category = $em->getRepository(Category::class)->find($id);
        if (!$category) return $this->json(['error' => 'Not found'], Response::HTTP_NOT_FOUND);
        return $this->json(['id' => $category->getId(), 'name' => $category->getName()], Response::HTTP_OK);
    }

    #[Route('', methods: ['POST'])]
    public function store(Request $request, EntityManagerInterface $em): JsonResponse
    {
        $data = json_decode($request->getContent(), true);
        $category = new Category();
        $category->setName($data['name'] ?? '');
        $em->persist($category);
        $em->flush();
        return $this->json(['id' => $category->getId(), 'name' => $category->getName()], Response::HTTP_CREATED);
    }

    #[Route('/{id}', methods: ['PUT', 'PATCH'])]
    public function update(int $id, Request $request, EntityManagerInterface $em): JsonResponse
    {
        $category = $em->getRepository(Category::class)->find($id);
        if (!$category) return $this->json(['error' => 'Not found'], Response::HTTP_NOT_FOUND);

        $data = json_decode($request->getContent(), true);
        if (!is_array($data) || !isset($data['name']) || !is_string($data['name']) || trim($data['name']) === '') {
            return $this->json(['error' => 'Invalid name'], Response::HTTP_BAD_REQUEST);
        }

        $category->setName($data['name']);
        $em->flush();

        return $this->json(['id' => $category->getId(), 'name' => $category->getName()], Response::HTTP_OK);
    }

    #[Route('/{id}', methods: ['DELETE'])]
    public function destroy(int $id, EntityManagerInterface $em): JsonResponse
    {
        $category = $em->getRepository(Category::class)->find($id);
        if (!$category) return $this->json(['error' => 'Not found'], Response::HTTP_NOT_FOUND);
        $em->remove($category);
        $em->flush();
        return $this->json(['message' => 'Deleted'], Response::HTTP_OK);
    }
}
