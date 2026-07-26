from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import SudokuBoardSerializer
from solver.core import solve, is_board_valid, generate_puzzle
from solver.core import solve_with_steps, get_all_candidates

class GenerateView(APIView):
    def get(self, request):

        difficulty = request.query_params.get('difficulty', 'easy').lower()

        if difficulty not in ('easy', 'medium', 'hard'):
            return Response(
                {"error": "Difficulty must be 'easy', 'medium', or 'hard'."},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        puzzle = generate_puzzle(difficulty=difficulty)
        return Response({"puzzle": puzzle}, status=status.HTTP_200_OK)

class SolveView(APIView):
    def post(self, request):
        serializer = SudokuBoardSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        board = serializer.validated_data['board']

        if not is_board_valid(board):
            return Response(
                {"error": "Invalid board: conflicting values present."},
                status=status.HTTP_400_BAD_REQUEST
            )

        # Work on a copy so we don't confuse original vs solved in response
        board_copy = [row[:] for row in board]
        solved = solve(board_copy)

        if not solved:
            return Response(
                {"error": "No solution exists for this board."},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response({"solution": board_copy}, status=status.HTTP_200_OK)

class SolveStepsView(APIView):
    def post(self, request):
        serializer = SudokuBoardSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        board = serializer.validated_data['board']

        if not is_board_valid(board):
            return Response(
                {"error": "Invalid board: conflicting values present."},
                status=status.HTTP_400_BAD_REQUEST
            )

        board_copy = [row[:] for row in board]
        solved, steps = solve_with_steps(board_copy)

        if not solved:
            return Response(
                {"error": "No solution exists for this board."},
                status=status.HTTP_400_BAD_REQUEST
            )

        return Response({"steps": steps}, status=status.HTTP_200_OK)

class CandidatesView(APIView):
    def post(self, request):
        serializer = SudokuBoardSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        board = serializer.validated_data['board']

        if not is_board_valid(board):
            return Response(
                {"error": "Invalid board: conflicting values present."},
                status=status.HTTP_400_BAD_REQUEST
            )

        candidates = get_all_candidates(board)
        return Response({"candidates": candidates}, status=status.HTTP_200_OK)