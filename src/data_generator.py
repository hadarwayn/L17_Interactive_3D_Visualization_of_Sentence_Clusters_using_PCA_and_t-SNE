"""
Domain-based Sentence Generator for L17 Project

Generates semantically appropriate sentences for 5 domains with 3 groups each.
Uses template-based generation to create balanced, meaningful sentences.
"""

import random
from typing import Dict, List, Tuple

# Seed for reproducibility
random.seed(42)


def get_domain_templates() -> Dict[str, Dict[str, List[str]]]:
    """
    Get sentence templates for all domains and groups.

    Returns:
        Dictionary mapping domain names to group templates.
    """
    return {
        "Sentiment": {
            "Positive": [
                "This product exceeded all my expectations in every way",
                "I absolutely love how well this works for my needs",
                "The quality is outstanding and worth every penny",
                "Best purchase I have made in a long time",
                "Highly recommend this to everyone I know",
                "The service was exceptional and very helpful",
                "Everything about this experience was wonderful",
                "I am so happy with my decision to buy this",
                "This has made my life so much easier and better",
                "Fantastic results that I never expected to see",
            ],
            "Negative": [
                "This product is a complete waste of money",
                "I am very disappointed with the poor quality",
                "The worst purchase I have ever made in my life",
                "Nothing works as advertised and it broke quickly",
                "Terrible customer service that ignored my complaints",
                "I regret buying this and want my money back",
                "The quality is absolutely terrible and cheap",
                "Do not waste your time or money on this product",
                "Everything about this was a huge disappointment",
                "I cannot believe how bad this experience was",
            ],
            "Neutral": [
                "The product arrived on time as expected",
                "It does what it says but nothing more",
                "Average quality that meets basic requirements",
                "Neither impressed nor disappointed with this item",
                "It works fine for the price I paid for it",
                "Standard product with no surprises either way",
                "Meets expectations without exceeding them at all",
                "Functional but not particularly noteworthy overall",
                "It serves its purpose adequately enough",
                "An ordinary product that gets the job done",
            ],
        },
        "Emotions": {
            "Happy": [
                "I just got promoted at work and I am thrilled",
                "Today is the best day of my entire life",
                "My heart is full of joy and gratitude right now",
                "I cannot stop smiling about the wonderful news",
                "Everything is going perfectly and I feel blessed",
                "This moment brings me so much pure happiness",
                "I am overjoyed with how things turned out today",
                "Life feels absolutely beautiful and amazing right now",
                "I am so grateful for all the good in my life",
                "Happiness is overflowing from my heart today",
            ],
            "Sad": [
                "I feel so alone and nobody understands me",
                "My heart is heavy with sorrow and grief",
                "Nothing seems to bring me joy anymore these days",
                "I cannot stop crying about what happened yesterday",
                "Life feels empty and meaningless right now",
                "I miss them so much it physically hurts me",
                "The pain in my heart just will not go away",
                "Everything feels dark and hopeless at the moment",
                "I am struggling to find any reason to smile",
                "This sadness seems to never end for me",
            ],
            "Angry": [
                "I am furious about how I was treated today",
                "This injustice makes my blood boil with rage",
                "I cannot believe they had the audacity to do that",
                "My patience has completely run out with this situation",
                "I am so mad I could scream at the top of my lungs",
                "How dare they disrespect me like that in public",
                "I have never been this angry in my entire life",
                "This outrageous behavior is completely unacceptable to me",
                "I demand answers and I want them right now",
                "The way they acted was absolutely infuriating",
            ],
        },
        "Activities": {
            "Sports": [
                "I love playing basketball with my friends every weekend",
                "Running a marathon was the most challenging thing ever",
                "Swimming laps in the pool is my favorite exercise",
                "The soccer match yesterday was incredibly exciting to watch",
                "Training for the tennis tournament takes all my energy",
                "Cycling through the mountains gives me such a rush",
                "The football game had everyone cheering loudly together",
                "Yoga helps me stay flexible and mentally focused daily",
                "Hiking up the trail was exhausting but so rewarding",
                "The championship boxing match was intense and thrilling",
            ],
            "Music": [
                "Playing the piano brings me so much inner peace",
                "The symphony concert last night was absolutely breathtaking",
                "Learning guitar chords has been my favorite hobby lately",
                "Singing in the choir fills my heart with pure joy",
                "The drum solo in that song was incredibly impressive",
                "Classical music helps me concentrate when I study",
                "The rock band performed an amazing show last weekend",
                "Composing my own melodies is creatively fulfilling for me",
                "Jazz music always puts me in a relaxed mood",
                "The violin concerto moved me to tears last night",
            ],
            "Reading": [
                "I finished reading an amazing mystery novel last night",
                "The library is my favorite place to spend quiet time",
                "Reading science fiction books expands my imagination greatly",
                "I love getting lost in historical fiction stories",
                "The biography I just read was truly inspirational",
                "Poetry helps me express emotions I cannot otherwise explain",
                "My book club meets every week to discuss novels",
                "Reading before bed helps me fall asleep peacefully",
                "The fantasy series I started is incredibly captivating",
                "Non-fiction books teach me new things every single day",
            ],
        },
        "Nature": {
            "Animals": [
                "The majestic elephant walked gracefully across the savanna",
                "Dolphins playing in the ocean waves are so beautiful",
                "My dog greets me with so much excitement every day",
                "The colorful butterfly landed gently on the flower",
                "Watching eagles soar through the sky is mesmerizing",
                "The playful kittens tumbled over each other adorably",
                "Wild horses running free is a breathtaking sight",
                "The wise owl hooted softly in the moonlit night",
                "Tropical fish swimming in coral reefs are stunning",
                "The curious squirrel gathered acorns for the winter",
            ],
            "Flowers": [
                "The red roses in the garden smell absolutely divine",
                "Sunflowers always turn their faces toward the warm sun",
                "The delicate cherry blossoms signal the arrival of spring",
                "Lavender fields stretch endlessly across the countryside",
                "Tulips of every color brighten up the landscape",
                "The lotus flower blooms beautifully in the calm pond",
                "Wild daisies grow along the peaceful country roadside",
                "Orchids require special care but their beauty is worth it",
                "The fragrant jasmine fills the evening air sweetly",
                "Hydrangeas change color based on the soil acidity",
            ],
            "Trees": [
                "The ancient oak tree has stood there for centuries",
                "Cherry trees in bloom create a pink canopy overhead",
                "Tall pine trees sway gently in the mountain breeze",
                "The weeping willow drapes gracefully over the stream",
                "Maple leaves turn brilliant red and orange in autumn",
                "The mighty redwood stands as the tallest tree ever",
                "Palm trees line the beautiful tropical beach perfectly",
                "Apple trees in the orchard are heavy with fruit",
                "The birch forest glows silver in the morning light",
                "Olive trees have provided food for thousands of years",
            ],
        },
        "Technology": {
            "ProgrammingLanguages": [
                "Python is my favorite language for data science projects",
                "JavaScript powers most interactive websites on the internet",
                "Learning Rust has improved my understanding of memory management",
                "Java remains popular for enterprise application development",
                "TypeScript adds helpful type safety to JavaScript code",
                "C++ offers powerful performance for system programming tasks",
                "Go was designed by Google for concurrent programming",
                "Swift is the preferred language for iOS app development",
                "Ruby makes web development elegant and developer-friendly",
                "Kotlin has become the standard for Android development",
            ],
            "WebFrameworks": [
                "React makes building interactive user interfaces much easier",
                "Django provides everything needed for web development in Python",
                "Vue.js is lightweight and perfect for single-page applications",
                "Express.js is a minimal framework for Node.js servers",
                "Angular is a comprehensive framework by Google for apps",
                "Flask offers simplicity and flexibility for Python web apps",
                "Next.js enables server-side rendering for React applications",
                "Spring Boot simplifies Java web application development greatly",
                "Laravel is an elegant PHP framework for web artisans",
                "FastAPI is blazingly fast for building Python APIs",
            ],
            "Databases": [
                "PostgreSQL is a powerful open-source relational database system",
                "MongoDB stores data in flexible JSON-like documents efficiently",
                "Redis is an in-memory data store for fast caching",
                "MySQL is one of the most widely used databases",
                "SQLite is perfect for embedded and mobile applications",
                "Elasticsearch enables powerful full-text search capabilities across data",
                "Cassandra handles massive amounts of distributed data well",
                "Oracle Database is trusted for enterprise-grade applications",
                "DynamoDB is a fully managed NoSQL database by AWS",
                "Neo4j is designed specifically for graph data relationships",
            ],
        },
    }


def generate_sentences(
    n_sentences: int,
    domain: str,
    groups: List[str]
) -> Tuple[List[str], List[str]]:
    """
    Generate semantically appropriate sentences for a given domain.

    Args:
        n_sentences: Total number of sentences to generate
        domain: Name of the domain (e.g., "Sentiment")
        groups: List of group names within the domain

    Returns:
        Tuple of (sentences list, labels list)
    """
    templates = get_domain_templates()

    if domain not in templates:
        raise ValueError(f"Unknown domain: {domain}")

    domain_templates = templates[domain]
    sentences = []
    labels = []

    per_group = n_sentences // 3
    remaining = n_sentences % 3

    for i, group in enumerate(groups):
        if group not in domain_templates:
            raise ValueError(f"Unknown group '{group}' in domain '{domain}'")

        group_templates = domain_templates[group]
        count = per_group + (1 if i < remaining else 0)

        # Generate sentences by cycling and modifying templates
        for j in range(count):
            template_idx = j % len(group_templates)
            base_sentence = group_templates[template_idx]

            # Add variation by appending modifiers
            if j >= len(group_templates):
                modifiers = [
                    " indeed", " truly", " really", " certainly",
                    " actually", " honestly", " definitely", " absolutely",
                ]
                modifier = modifiers[j % len(modifiers)]
                sentence = base_sentence + modifier
            else:
                sentence = base_sentence

            sentences.append(sentence)
            labels.append(group)

    # Shuffle to mix groups
    combined = list(zip(sentences, labels))
    random.shuffle(combined)
    sentences, labels = zip(*combined) if combined else ([], [])

    return list(sentences), list(labels)


def balance_groups(
    sentences: List[str],
    labels: List[str]
) -> Tuple[List[str], List[str]]:
    """
    Ensure equal distribution across groups.

    Args:
        sentences: List of sentences
        labels: List of corresponding labels

    Returns:
        Balanced tuple of (sentences, labels)
    """
    from collections import Counter

    label_counts = Counter(labels)
    min_count = min(label_counts.values())

    balanced_sentences = []
    balanced_labels = []
    group_counts = {label: 0 for label in set(labels)}

    for sentence, label in zip(sentences, labels):
        if group_counts[label] < min_count:
            balanced_sentences.append(sentence)
            balanced_labels.append(label)
            group_counts[label] += 1

    return balanced_sentences, balanced_labels


def validate_sentence_quality(sentences: List[str]) -> bool:
    """
    Validate that generated sentences meet quality standards.

    Args:
        sentences: List of sentences to validate

    Returns:
        True if all sentences pass quality checks
    """
    if not sentences:
        return False

    for sentence in sentences:
        # Check minimum length
        if len(sentence) < 10:
            return False
        # Check for empty or whitespace-only
        if not sentence.strip():
            return False
        # Check for duplicate words
        words = sentence.lower().split()
        if len(words) < 3:
            return False

    # Check for duplicates
    if len(sentences) != len(set(sentences)):
        return False

    return True
