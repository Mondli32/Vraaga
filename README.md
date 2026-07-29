# Reading Data from Various Data Sources for Automation Testing

## Problem Summary

In automation testing, **test data** can come from various **data sources** such as spreadsheets or databases. When automation scripts are tightly coupled to one data source, any change requires modifying the existing code, making it difficult to **maintain**, **reuse**, and **extend**.

The goal is to design a solution that allows automation to retrieve data from **multiple sources** without changing the test scripts. This results in a more **flexible**, **scalable**, and **maintainable** automation framework.

### Problem Diagram

![Problem Diagram](./media/01-problem-diagram.png)

### Desired Outcome

![Desired Outcome](./media/02-desired-outcome.png)

---

## Approach

### Phase 1: Understand the Problem

- Understand the business problem.
- Identify the desired outcome.
- Identify the inputs and outputs.
- Ignore implementation details.
- Focus on **what** needs to be achieved.

Checkpoint Question:

> Can I clearly explain the problem and the expected outcome without discussing the solution?

### Phase 2: Build a Proof of Concept

- Build the **simplest** working solution.
- Verify that the problem can be solved.
- Focus on **correctness**, not code quality.
- Validate the expected output.
- Avoid premature optimisation.

Checkpoint Question:

> Can I prove that my solution works, even if the code isn't well designed yet?

### Phase 3: Organise the Solution

- Separate responsibilities.
- Group related data and behaviour together.
- Hide implementation details.
- Reduce dependencies between components.
- Keep each component focused on **one responsibility**.

Checkpoint Question:

> Is each component responsible for one clear task without exposing unnecessary details?

### Phase 4: Create a Common Contract

- Identify **common** behaviour.
- Define what every component must provide.
- Standardise how components are used.
- Focus on **behaviour**, not implementation.
- Make future extensions predictable.

Checkpoint Question:

> Can every component be used in the same way, regardless of how it works internally?

### Phase 5: Make Components Interchangeable

- Replace conditional logic with common behaviour.
- **Swap** components without changing the rest of the application.
- Depend on the contract, not the implementation.
- Keep existing code **unchanged** when adding new components.
- Design for **extension** rather than modification.

Checkpoint Question:

> Can I replace one component with another without changing the code that uses it?

### Phase 6: Improve the Data Representation

- Evaluate whether the data is easy to use.
- Replace generic structures with meaningful objects.
- Improve readability and discoverability.
- Model the business domain.
- Make the code easier to understand.

Checkpoint Question:

> Does my data accurately represent the real-world concept it models?

### Phase 7: Reuse Common Functionality

- Identify duplicated logic.
- Extract shared functionality.
- Reuse common implementation.
- Keep specialised behaviour where needed.
- Reduce maintenance effort.

Checkpoint Question:

> Can I remove duplicated code by sharing common functionality without losing flexibility?

## Other Resources

### Excel Terminology

![Excel Terminology](./media/03-screen-excel-tooltip.webp)

### Script to create a table

```sql
CREATE TABLE user_data (
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    user_type VARCHAR(10) NOT NULL,
    email VARCHAR(200) NOT NULL,
    password VARCHAR(255) NOT NULL
);
```

### Data to insert into database

```sql
INSERT INTO user_data (user_type, email, password)
VALUES
    ('User', 'user@gmail.com', '@user123'),
    ('Admin', 'admin@gmail.com', '@admin123'),
    ('Instructor', 'instructor@gmail.com', '@ins123');
```
