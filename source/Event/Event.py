from abc import ABC
from enum import Enum


class Event(ABC):
    def __init__(self, timestamp: int):
        self.timestamp = timestamp


class Tag(Enum):
    BINARY_SEARCH = 'BINARY_SEARCH'
    BITMASKS = 'BITMASKS'
    BRUTE_FORCE = 'BRUTE_FORCE'
    CONSTRUCTIVE = 'CONSTRUCTIVE'
    DATA_STRUCTURES = 'DATA_STRUCTURES'
    DFS = 'DFS'
    DIVIDE_AND_CONQUER = 'DIVIDE_AND_CONQUER'
    DYNAMIC_PROGRAMMING = 'DYNAMIC_PROGRAMMING'
    EXPRESSION_PARSING = 'EXPRESSION_PARSING'
    FAST_FOURIER_TRANSFORM = 'FAST_FOURIER_TRANSFORM'
    FLOW = 'FLOW'
    GEOMETRY = 'GEOMETRY'
    GRAPH = 'GRAPH'
    GREEDY = 'GREEDY'
    HASHING = 'HASHING'
    IMPLEMENTATION = 'IMPLEMENTATION'
    INTERACTIVE = 'INTERACTIVE'
    MATH = 'MATH'
    MATRICES = 'MATRICES'
    SORTING = 'SORTING'
    STRING = 'STRING'
    TWO_POINTERS = 'TWO_POINTERS'
    TREE = 'TREE'
    OTHER = 'OTHER'


class ParticipationType(Enum):
    PRACTICE = 'PRACTICE'
    VIRTUAL = 'VIRTUAL'
    OUT_OF_COMPETITION = 'OUT_OF_COMPETITION'
    CONTESTANT = 'CONTESTANT'


class Verdict(Enum):
    OK = 'OK'
    SKIPPED = 'SKIPPED'
    WRONG_ANSWER = 'WRONG_ANSWER'
    RUNTIME_ERROR = 'RUNTIME_ERROR'
    TIME_LIMIT_EXCEEDED = 'TIME_LIMIT_EXCEEDED'
    MEMORY_LIMIT_EXCEEDED = 'MEMORY_LIMIT_EXCEEDED'
    IDLENESS_LIMIT_EXCEEDED = 'IDLENESS_LIMIT_EXCEEDED'
    OTHER = 'OTHER'


class ProgrammingLanguage(Enum):
    CPP = 'CPP'
    PYTHON = 'PYTHON'
    JAVA = 'JAVA'
    C = 'C'
    CSHARP = 'CSHARP'
    JAVASCRIPT = 'JAVASCRIPT'
    RUST = 'RUST'
    OTHER = 'OTHER'


class Rank(Enum):
    NEWBIE = 0
    PUPIL = 1
    SPECIALIST = 2
    EXPERT = 3
    CANDIDATE_MASTER = 4
    MASTER = 5
    INTERNATIONAL_MASTER = 6
    GRANDMASTER = 7
    INTERNATIONAL_GRANDMASTER = 8
    LEGENDARY_GRANDMASTER = 9
    SELF = 10


class SubmissionEvent(Event):
    def __init__(
        self,
        timestamp: int,
        problem_name: str,
        rating: int,
        tags: list[Tag],
        participation_type: ParticipationType,
        verdict: Verdict,
        programming_language: ProgrammingLanguage,
        time_consumed_milliseconds: int,
        memory_consumed_bytes: int,
    ):
        super().__init__(timestamp)
        self.problem_name = problem_name
        self.rating = rating
        self.tags = tags
        self.participation_type = participation_type
        self.verdict = verdict
        self.programming_language = programming_language
        self.time_consumed_milliseconds = time_consumed_milliseconds
        self.memory_consumed_bytes = memory_consumed_bytes


class RatingUpdateEvent(Event):
    def __init__(self, timestamp: int, old_rating: int, new_rating: int):
        super().__init__(timestamp)
        self.old_rating = old_rating
        self.new_rating = new_rating
        if new_rating >= 4000:
            self.rank = Rank.SELF
        elif new_rating >= 3000:
            self.rank = Rank.LEGENDARY_GRANDMASTER
        elif new_rating >= 2600:
            self.rank = Rank.INTERNATIONAL_GRANDMASTER
        elif new_rating >= 2400:
            self.rank = Rank.GRANDMASTER
        elif new_rating >= 2300:
            self.rank = Rank.INTERNATIONAL_MASTER
        elif new_rating >= 2100:
            self.rank = Rank.MASTER
        elif new_rating >= 1900:
            self.rank = Rank.CANDIDATE_MASTER
        elif new_rating >= 1600:
            self.rank = Rank.EXPERT
        elif new_rating >= 1400:
            self.rank = Rank.SPECIALIST
        elif new_rating >= 1200:
            self.rank = Rank.PUPIL
        else:
            self.rank = Rank.NEWBIE


class BlogEvent(Event):
    def __init__(self, timestamp: int):
        super().__init__(timestamp)
