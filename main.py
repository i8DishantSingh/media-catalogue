
class Moive:
    def __init__(self, title, year, director, duration,) -> None:

        if not title.strip():
            raise ValueError('Title cannot be empty')
        if not director.strip():
            raise ValueError('Director cannot be empty')
        if duration <= 0:
            raise ValueError('Duration must be positive')
        if year < 1895:
            raise ValueError('Year must be 1895 or later')
        self.title = title 
        self.director = director
        self.duration = duration
        self.year = year

    def __str__(self) -> str:
        return f'{self.title} ({self.year}) - {self.duration} min, {self.director}'        