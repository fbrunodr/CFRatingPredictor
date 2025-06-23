from typing import Any, Callable, Iterable, Optional

from source.Event.Event import (BlogEvent, ParticipationType,
                                ProgrammingLanguage, RatingUpdateEvent,
                                SubmissionEvent, Verdict)
from source.User.User import Region, User

MONTH_IN_SECONDS = 30 * 24 * 60 * 60


def n_unique_ac(submissions: list[SubmissionEvent]) -> int:
    # Unlikely for two problems to have the same name
    return len(set([submission.problem_name for submission in submissions if submission.verdict == Verdict.OK]))


def proportion(iterable: Iterable[Any], predicate: Callable[[Any], bool]) -> float:
    if len(iterable) == 0:
        return 0
    return sum(1 for x in iterable if predicate(x)) / len(iterable)


def count_true(iterable: Iterable[Any], predicate: Callable[[Any], bool]) -> int:
    return sum(1 for x in iterable if predicate(x))


def extract_features(user: User, timeCutoff: int) -> Optional[dict[str, int | float | str]]:
    events = user.get_events(timeCutoff)
    rating_updates = [event for event in events if isinstance(event, RatingUpdateEvent)]
    submissions = [event for event in events if isinstance(event, SubmissionEvent)]
    blogs = [event for event in events if isinstance(event, BlogEvent)]
    last_three_months_submissions = [event for event in submissions if event.timestamp > timeCutoff - 3 * MONTH_IN_SECONDS]
    last_six_months_submissions = [event for event in submissions if event.timestamp > timeCutoff - 6 * MONTH_IN_SECONDS]
    last_twelve_months_submissions = [event for event in submissions if event.timestamp > timeCutoff - 12 * MONTH_IN_SECONDS]

    if len(rating_updates) < 5:
        return None

    curr_rating = rating_updates[-1].new_rating
    curr_rank = rating_updates[-1].rank
    best_rating_update = max(rating_updates, key=lambda e: e.new_rating)

    return {
        'curr_rating': curr_rating,
        'second_last_rating_rel': rating_updates[-2].new_rating - curr_rating,
        'third_last_rating_rel': rating_updates[-3].new_rating - curr_rating,
        'fourth_last_rating_rel': rating_updates[-4].new_rating - curr_rating,
        'fifth_last_rating_rel': rating_updates[-5].new_rating - curr_rating,

        'rating_delta_3m': user.get_rating_at_time(timeCutoff - 3 * MONTH_IN_SECONDS) - curr_rating,
        'rating_delta_6m': user.get_rating_at_time(timeCutoff - 6 * MONTH_IN_SECONDS) - curr_rating,
        'rating_delta_12m': user.get_rating_at_time(timeCutoff - 12 * MONTH_IN_SECONDS) - curr_rating,

        'ac_same_level_3m': n_unique_ac(list(filter(lambda x: curr_rating - 200 <= x.rating and x.rating <= curr_rating + 200, last_three_months_submissions))),
        'ac_above_level_3m': n_unique_ac(list(filter(lambda x: curr_rating + 200 < x.rating and x.rating <= curr_rating + 400, last_three_months_submissions))),
        'ac_much_above_level_3m': n_unique_ac(list(filter(lambda x: curr_rating + 400 < x.rating, last_three_months_submissions))),
        'ac_below_level_3m': n_unique_ac(list(filter(lambda x: curr_rating - 400 <= x.rating and x.rating < curr_rating - 200, last_three_months_submissions))),
        'ac_much_below_level_3m': n_unique_ac(list(filter(lambda x: x.rating < curr_rating - 400, last_three_months_submissions))),

        'ac_same_level_6m': n_unique_ac(list(filter(lambda x: curr_rating - 200 <= x.rating and x.rating <= curr_rating + 200, last_six_months_submissions))),
        'ac_above_level_6m': n_unique_ac(list(filter(lambda x: curr_rating + 200 < x.rating and x.rating <= curr_rating + 400, last_six_months_submissions))),
        'ac_much_above_level_6m': n_unique_ac(list(filter(lambda x: curr_rating + 400 < x.rating, last_six_months_submissions))),
        'ac_below_level_6m': n_unique_ac(list(filter(lambda x: curr_rating - 400 <= x.rating and x.rating < curr_rating - 200, last_six_months_submissions))),
        'ac_much_below_level_6m': n_unique_ac(list(filter(lambda x: x.rating < curr_rating - 400, last_six_months_submissions))),

        'ac_same_level_12m': n_unique_ac(list(filter(lambda x: curr_rating - 200 <= x.rating and x.rating <= curr_rating + 200, last_twelve_months_submissions))),
        'ac_above_level_12m': n_unique_ac(list(filter(lambda x: curr_rating + 200 < x.rating and x.rating <= curr_rating + 400, last_twelve_months_submissions))),
        'ac_much_above_level_12m': n_unique_ac(list(filter(lambda x: curr_rating + 400 < x.rating, last_twelve_months_submissions))),
        'ac_below_level_12m': n_unique_ac(list(filter(lambda x: curr_rating - 400 <= x.rating and x.rating < curr_rating - 200, last_twelve_months_submissions))),
        'ac_much_below_level_12m': n_unique_ac(list(filter(lambda x: x.rating < curr_rating - 400, last_twelve_months_submissions))),

        'training_count_3m': count_true(last_three_months_submissions, lambda x: x.participation_type == ParticipationType.PRACTICE),
        'virtual_count_3m': count_true(last_three_months_submissions, lambda x: x.participation_type == ParticipationType.VIRTUAL),
        'out_of_competition_count_3m': count_true(last_three_months_submissions, lambda x: x.participation_type == ParticipationType.OUT_OF_COMPETITION),
        'contestant_count_3m': count_true(last_three_months_submissions, lambda x: x.participation_type == ParticipationType.CONTESTANT),

        'training_count_6m': count_true(last_six_months_submissions, lambda x: x.participation_type == ParticipationType.PRACTICE),
        'virtual_count_6m': count_true(last_six_months_submissions, lambda x: x.participation_type == ParticipationType.VIRTUAL),
        'out_of_competition_count_6m': count_true(last_six_months_submissions, lambda x: x.participation_type == ParticipationType.OUT_OF_COMPETITION),
        'contestant_count_6m': count_true(last_six_months_submissions, lambda x: x.participation_type == ParticipationType.CONTESTANT),

        'training_count_12m': count_true(last_twelve_months_submissions, lambda x: x.participation_type == ParticipationType.PRACTICE),
        'virtual_count_12m': count_true(last_twelve_months_submissions, lambda x: x.participation_type == ParticipationType.VIRTUAL),
        'out_of_competition_count_12m': count_true(last_twelve_months_submissions, lambda x: x.participation_type == ParticipationType.OUT_OF_COMPETITION),
        'contestant_count_12m': count_true(last_twelve_months_submissions, lambda x: x.participation_type == ParticipationType.CONTESTANT),

        'cpp_proportion_6m': proportion(last_six_months_submissions, lambda x: x.programming_language == ProgrammingLanguage.CPP),
        'c_proportion_6m': proportion(last_six_months_submissions, lambda x: x.programming_language == ProgrammingLanguage.C),
        'python_proportion_6m': proportion(last_six_months_submissions, lambda x: x.programming_language == ProgrammingLanguage.PYTHON),
        'java_proportion_6m': proportion(last_six_months_submissions, lambda x: x.programming_language == ProgrammingLanguage.JAVA),

        'skipped_last_12m': count_true(last_twelve_months_submissions, lambda x: x.verdict == Verdict.SKIPPED),
        'skipped_during_contest_12m': count_true(last_twelve_months_submissions, lambda x: x.verdict == Verdict.SKIPPED and x.participation_type == ParticipationType.CONTESTANT),

        'max_rating': best_rating_update.new_rating,
        'max_rating_rel': best_rating_update.new_rating - curr_rating,
        'rank': curr_rank.value,
        'max_rank': best_rating_update.rank.value,
        'max_rank_rel': best_rating_update.rank.value - curr_rank.value,

        'n_contests': len(rating_updates),
        'time_since_account_creation_weeks': (timeCutoff - user.account_creation_time) // (7 * 24 * 60 * 60),

        'n_blogs': len(blogs),

        'region': user.region.value,
    }
