# Job Feed

A job listing platform built as part of the Beep Engineering Hiring Task (Frontend Track).

The project focuses on presenting job listings in a clean, searchable interface while fixing issues in the existing job-feed processing logic.

## Live Demo

[Job Feed – Live Application](https://job-feed-starter-azure.vercel.app)

## GitHub Repository

[arpann-singh/job-feed-starter](https://github.com/arpann-singh/job-feed-starter)

## Features

- **Job Listings:** Displays available job opportunities in a structured feed.
- **City Filter:** Filter job listings by location.
- **Live Filter Counts:** Shows the number of matching listings.
- **Search:** Search for jobs by role or company.
- **URL-based Filters:** Search and filter selections are reflected in the URL.
- **Newest First:** Displays the latest job listings first.
- **Responsive Interface:** Designed with a mobile-first approach.

## Key Fixes

Several issues were identified and fixed in the existing feed-processing logic.

### 1. Experience Range Parsing

**Problem:** The `min_years` field was extracting the last number from an experience range instead of the minimum experience requirement.

**Fix:** Updated the parsing logic to correctly extract the first number from the experience range.

### 2. City Normalization

**Problem:** City aliases were case-sensitive, which could cause equivalent city names to be treated differently.

**Fix:** Updated `normalize_city` to handle city aliases consistently regardless of letter casing.

### 3. Duplicate Job Detection

**Problem:** Duplicate detection was case-sensitive and relied on raw string comparisons.

**Fix:** Improved the `dedupe` logic to handle case differences when identifying duplicate job listings.

### 4. Fresher Feed Filtering

**Problem:** Deduplication was performed before filtering fresher jobs. This caused some fresher listings to be removed before the fresher-specific filter could process them.

**Fix:** Changed the processing order to filter fresher listings first and then perform deduplication.

**Result:** The fresher feed now retains the expected listings, and the overall feed count is 176 instead of 164.

## Filtering Example

Filters can be combined through URL query parameters.

Example:

```text
?city=Pune&q=analyst
```

This applies the Pune city filter and searches for analyst-related listings.

## Getting Started

### Prerequisites

- Git
- Node.js
- npm

### Installation

Clone the repository:

```bash
git clone https://github.com/arpann-singh/job-feed-starter.git
```

Navigate to the project directory:

```bash
cd job-feed-starter
```

Install dependencies:

```bash
npm install
```

### Run Locally

Start the development server:

```bash
npm run dev
```

Open the local URL displayed in your terminal.

## Project Structure

The project contains the frontend application and the job-feed processing logic.

Refer to the repository structure for the exact location of individual components and scripts.

## Validation

The feed-processing changes were tested against the identified issues.

The fixes address:

- Experience range parsing.
- Case-insensitive city normalization.
- Case-insensitive duplicate detection.
- Correct fresher filtering and deduplication order.

The resulting feed contains 176 listings.

## Deployment

The application is deployed using Vercel.

**Live Application:**  
https://job-feed-starter-azure.vercel.app

## Documentation

Additional implementation notes and technical details are available in `NOTES.md`, if included in the repository.

## Author

**Arpan Singh**

GitHub: [arpann-singh](https://github.com/arpann-singh)

---

Built as part of the **Beep Engineering Hiring Task — Frontend Track**.
