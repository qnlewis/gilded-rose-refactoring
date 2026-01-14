# 🌹 Gilded Rose Refactoring Kata

A refactoring project that transforms a monolithic, difficult-to-maintain legacy codebase into a clean, modular, and testable object-oriented system.

### 🎯 The Problem
The original codebase consisted of a single update method with deeply nested conditionals (`if/else` hell) handling complex business logic for inventory updates. Adding a new item type ("Conjured") was impossible without breaking existing functionality. The goal was to untangle this logic while ensuring all original behaviors remained intact.

### 🛠 Tech Stack
* **Language:** Python 3
* **Concepts:** Refactoring, SOLID Principles (specifically SRP), Inheritance, Unit Testing
* **Testing:** `unittest`

### ✨ Key Features
* **Modular Logic:** Broke down the massive `update_quality` function into small, readable helper methods like `_increase_quality` and `_handle_expired_item`.
* **Safety Net:** Implemented a comprehensive test suite *before* touching the production code to ensure zero regressions during refactoring.
* **Extensibility:** The new structure allows for easily adding new item types (like "Conjured") by isolating their specific rules from the general update logic.

### 💡 Challenges & Learnings
* **Legacy Code Fear:** The hardest part was touching code that "works" but looks terrible. I learned to use **Pinning Tests**—writing tests that lock in the *current* behavior (even bugs)—so I could refactor with confidence.
* **Boolean Complexity:** Simplifying conditions like `if item.name != "Aged Brie" and item.name != "Backstage passes..."` into positive, readable checks was crucial for long-term maintenance.
