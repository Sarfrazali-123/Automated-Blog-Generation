
# Automated Blog Generation System

An automated system that generates high-quality blog posts from a given topic using LangGraph. The system uses a two-step process: generating an outline first, then transforming it into a full-length blog post.

## How it Works

### Step 1: Generate Outline 📝

The system takes a user-provided topic and generates a structured outline. This breakdown helps in organizing the blog into key sections, ensuring content flow and relevance.

### Step 2: Generate Blog Content 🖋️

With the outline generated in Step 1, the system then creates the full blog content. It ensures that each section of the outline is fully elaborated into a coherent, informative, and engaging blog post.

## LangGraph Workflow Design

The system leverages **LangGraph** to design an efficient, node-based workflow for content generation:

### Node 1: Create Outline 📋

* **Functionality:** Generates a detailed blog outline based on the user-provided topic.
* **Outcome:** A structured breakdown of key points and sub-topics for the blog.

### Node 2: Create Blog Content 🖊️

* **Functionality:** Generates the full-length blog based on the provided topic and outline.
* **Outcome:** A complete blog post that aligns with the initial structure, providing valuable insights.

## Key Features

* **Efficient Workflow 🚀:** Smoothly transitions from outline creation to full content generation.
* **Node-based Process ⚙️:** Clearly defined nodes for specific tasks, ensuring easy-to-understand workflow logic.
* **Real-Time Streaming ⏱️:** Blog content is streamed progressively to the user, offering a dynamic and engaging experience.

## Demo


## Results
![Alt Text](https://github.com/Sarfrazali-123/Automated-Blog-Generation/blob/f2f8d6bf3d1f9eefa56051f5d1d54e9ee86d8465/see-1.PNG)


Check out the demo to see how the system works in action. 🎥

## Technologies Used

* **LangGraph:** Workflow orchestration
* **Python:** Programming language for building the system
* **Machine Learning:** For content generation

## Setup and Installation

To get started with the blog generation system, follow these steps:

### Prerequisites

* Python 3.x
* LangGraph (Make sure to install it via `pip` or from the official repository)

### Installation Steps

1. Clone the repository:

   ```bash
   git clone https://github.com/yourusername/blog-generation-system.git
   cd blog-generation-system
   ```

2. Install the required dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Run the system:

   ```bash
   python blog_generation_system.py
   ```

### Usage

1. Provide a topic (e.g., "AI in Healthcare").
2. The system will generate a detailed outline.
3. The system will then use the outline to generate the full blog post.

## Contributing

Feel free to contribute by submitting pull requests. You can also report bugs or suggest improvements.

## License

This project is licensed under the MIT License.

