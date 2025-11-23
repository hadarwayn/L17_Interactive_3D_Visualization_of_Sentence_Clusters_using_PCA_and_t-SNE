"""
User Interface Module for L17 Project

Provides command-line prompts for sentence count, domain selection,
and test sentence count with input validation.
"""

from typing import Tuple, List, Optional

# Domain definitions with their groups
DOMAINS = {
    1: ("Sentiment", ["Positive", "Negative", "Neutral"]),
    2: ("Emotions", ["Happy", "Sad", "Angry"]),
    3: ("Activities", ["Sports", "Music", "Reading"]),
    4: ("Nature", ["Animals", "Flowers", "Trees"]),
    5: ("Technology", ["ProgrammingLanguages", "WebFrameworks", "Databases"]),
}


def display_welcome_message() -> None:
    """Display the welcome banner for L17."""
    print("=" * 60)
    print("  L17 - Interactive 3D Visualization of Sentence Clusters")
    print("  with Full ML Pipeline")
    print("=" * 60)
    print()


def prompt_sentence_count() -> int:
    """
    Prompt user for the number of sentences to generate.

    Returns:
        Number of sentences (between 9 and 1000, adjusted to multiple of 3)
    """
    print("Step 1: Dataset Generation")
    print("-" * 30)
    print("How many sentences would you like to generate?")
    print("(Minimum: 9, Default: 100, Maximum: 1000)")

    while True:
        user_input = input("Your choice [100]: ").strip()
        if not user_input:
            return 99  # Default, will be adjusted to 99

        try:
            count = int(user_input)
            if count < 9:
                print("Minimum is 9 sentences. Please try again.")
                continue
            if count > 1000:
                print("Maximum is 1000 sentences. Please try again.")
                continue
            # Adjust to nearest multiple of 3
            adjusted = (count // 3) * 3
            if adjusted != count:
                print(f"Adjusted to {adjusted} for equal distribution across 3 groups.")
            return adjusted
        except ValueError:
            print("Please enter a valid number.")


def prompt_domain_selection() -> Tuple[int, str, List[str]]:
    """
    Prompt user to select a sentence domain.

    Returns:
        Tuple of (domain_id, domain_name, list of group names)
    """
    print()
    print("Step 2: Choose Domain")
    print("-" * 30)
    print("Select a sentence domain:")

    for domain_id, (name, groups) in DOMAINS.items():
        groups_str = " / ".join(groups)
        print(f"  {domain_id}. {name} ({groups_str})")

    while True:
        user_input = input("\nYour choice (1-5) [1]: ").strip()
        if not user_input:
            domain_id = 1
        else:
            try:
                domain_id = int(user_input)
            except ValueError:
                print("Please enter a number between 1 and 5.")
                continue

        if domain_id not in DOMAINS:
            print("Please enter a number between 1 and 5.")
            continue

        name, groups = DOMAINS[domain_id]
        print(f"Selected: {name} ({', '.join(groups)})")
        return domain_id, name, groups


def prompt_test_count() -> int:
    """
    Prompt user for the number of test sentences for KNN classification.

    Returns:
        Number of test sentences (between 3 and 50)
    """
    print()
    print("Step 3: Test Sentences for Classification")
    print("-" * 30)
    print("How many test sentences for KNN classification?")
    print("(Minimum: 3, Default: 10, Maximum: 50)")

    while True:
        user_input = input("Your choice [10]: ").strip()
        if not user_input:
            return 9  # Default, adjusted to multiple of 3

        try:
            count = int(user_input)
            if count < 3:
                print("Minimum is 3 test sentences. Please try again.")
                continue
            if count > 50:
                print("Maximum is 50 test sentences. Please try again.")
                continue
            # Adjust to multiple of 3
            adjusted = (count // 3) * 3
            if adjusted < 3:
                adjusted = 3
            if adjusted != count:
                print(f"Adjusted to {adjusted} for equal distribution across 3 groups.")
            return adjusted
        except ValueError:
            print("Please enter a valid number.")


def validate_user_inputs(
    n_sentences: int,
    domain_choice: int,
    n_test: int
) -> Tuple[bool, Optional[str]]:
    """
    Validate all user inputs before processing.

    Args:
        n_sentences: Number of sentences to generate
        domain_choice: Domain selection (1-5)
        n_test: Number of test sentences

    Returns:
        Tuple of (is_valid, error_message). error_message is None if valid.
    """
    if not 9 <= n_sentences <= 1000:
        return False, "Sentence count must be between 9 and 1000"

    if n_sentences % 3 != 0:
        return False, "Sentence count must be a multiple of 3"

    if not 1 <= domain_choice <= 5:
        return False, "Domain choice must be between 1 and 5"

    if not 3 <= n_test <= 50:
        return False, "Test sentences must be between 3 and 50"

    return True, None


def display_configuration_summary(
    n_sentences: int,
    domain_name: str,
    groups: List[str],
    n_test: int
) -> None:
    """
    Display a summary of the user's configuration choices.

    Args:
        n_sentences: Number of training sentences
        domain_name: Name of the selected domain
        groups: List of group names in the domain
        n_test: Number of test sentences
    """
    print()
    print("=" * 60)
    print("Configuration Summary")
    print("=" * 60)
    print(f"  Training sentences: {n_sentences} ({n_sentences // 3} per group)")
    print(f"  Domain: {domain_name}")
    print(f"  Groups: {', '.join(groups)}")
    print(f"  Test sentences: {n_test}")
    print("=" * 60)
    print()


def get_user_configuration() -> Tuple[int, str, List[str], int]:
    """
    Run the complete user configuration flow.

    Returns:
        Tuple of (n_sentences, domain_name, groups, n_test)
    """
    display_welcome_message()
    n_sentences = prompt_sentence_count()
    domain_id, domain_name, groups = prompt_domain_selection()
    n_test = prompt_test_count()

    is_valid, error = validate_user_inputs(n_sentences, domain_id, n_test)
    if not is_valid:
        raise ValueError(f"Invalid configuration: {error}")

    display_configuration_summary(n_sentences, domain_name, groups, n_test)
    return n_sentences, domain_name, groups, n_test
