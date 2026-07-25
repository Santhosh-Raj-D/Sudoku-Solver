from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .serializers import SudokuBoardSerializer
from solver.core import solve, is_board_valid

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