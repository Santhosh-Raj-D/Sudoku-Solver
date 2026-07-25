from rest_framework import serializers

class SudokuBoardSerializer(serializers.Serializer):
    board = serializers.ListField(
        child=serializers.ListField(
            child=serializers.IntegerField(min_value=0, max_value=9)
        )
    )

    def validate_board(self, value):
        if len(value) != 9:
            raise serializers.ValidationError("Board must have exactly 9 rows.")
        for row in value:
            if len(row) != 9:
                raise serializers.ValidationError("Each row must have exactly 9 columns.")
        return value