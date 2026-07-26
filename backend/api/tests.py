from django.test import TestCase

# Create your tests here.
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status

class SolveViewTests(APITestCase):
    def test_solve_valid_board(self):
        board = [
            [5, 3, 0, 0, 7, 0, 0, 0, 0],
            [6, 0, 0, 1, 9, 5, 0, 0, 0],
            [0, 9, 8, 0, 0, 0, 0, 6, 0],
            [8, 0, 0, 0, 6, 0, 0, 0, 3],
            [4, 0, 0, 8, 0, 3, 0, 0, 1],
            [7, 0, 0, 0, 2, 0, 0, 0, 6],
            [0, 6, 0, 0, 0, 0, 2, 8, 0],
            [0, 0, 0, 4, 1, 9, 0, 0, 5],
            [0, 0, 0, 0, 8, 0, 0, 7, 9]
        ]
        response = self.client.post(reverse('solve'), {"board": board}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('solution', response.data)

    def test_solve_conflicting_board(self):
        board = [
            [5, 5, 0, 0, 7, 0, 0, 0, 0],
            [6, 0, 0, 1, 9, 5, 0, 0, 0],
            [0, 9, 8, 0, 0, 0, 0, 6, 0],
            [8, 0, 0, 0, 6, 0, 0, 0, 3],
            [4, 0, 0, 8, 0, 3, 0, 0, 1],
            [7, 0, 0, 0, 2, 0, 0, 0, 6],
            [0, 6, 0, 0, 0, 0, 2, 8, 0],
            [0, 0, 0, 4, 1, 9, 0, 0, 5],
            [0, 0, 0, 0, 8, 0, 0, 7, 9]
        ]
        response = self.client.post(reverse('solve'), {"board": board}, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

class GenerateViewTests(APITestCase):
    def test_generate_default_difficulty(self):
        response = self.client.get(reverse('generate'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('puzzle', response.data)

    def test_generate_invalid_difficulty(self):
        response = self.client.get(reverse('generate'), {'difficulty': 'impossible'})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)

    def test_generate_easy_has_more_clues_than_hard(self):
        easy_response = self.client.get(reverse('generate'), {'difficulty': 'easy'})
        hard_response = self.client.get(reverse('generate'), {'difficulty': 'hard'})

        easy_clues = sum(1 for row in easy_response.data['puzzle'] for cell in row if cell != 0)
        hard_clues = sum(1 for row in hard_response.data['puzzle'] for cell in row if cell != 0)

        self.assertGreater(easy_clues, hard_clues)

class CandidatesViewTests(APITestCase):
    def test_candidates_valid_board(self):
        board = [
            [5, 3, 0, 0, 7, 0, 0, 0, 0],
            [6, 0, 0, 1, 9, 5, 0, 0, 0],
            [0, 9, 8, 0, 0, 0, 0, 6, 0],
            [8, 0, 0, 0, 6, 0, 0, 0, 3],
            [4, 0, 0, 8, 0, 3, 0, 0, 1],
            [7, 0, 0, 0, 2, 0, 0, 0, 6],
            [0, 6, 0, 0, 0, 0, 2, 8, 0],
            [0, 0, 0, 4, 1, 9, 0, 0, 5],
            [0, 0, 0, 0, 8, 0, 0, 7, 9]
        ]
        response = self.client.post(reverse('candidates'), {"board": board}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('candidates', response.data)
        self.assertEqual(response.data['candidates'][0][0], [])
        self.assertGreater(len(response.data['candidates'][0][2]), 0)

        