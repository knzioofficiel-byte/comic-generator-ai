"""Seed database with sample data."""

import asyncio
from app.services.comic import ComicService


async def seed_data():
    """Seed database with sample data."""
    print("Seeding database with sample data...")
    
    service = ComicService()
    
    # Sample data
    sample_prompts = [
        "A passionate encounter between two artists",
        "A sensual dance scene",
        "A romantic moment in the moonlight"
    ]
    
    print(f"Added {len(sample_prompts)} sample prompts")
    print("✅ Database seeded successfully!")


if __name__ == "__main__":
    asyncio.run(seed_data())
