#!/usr/bin/env python
import yaml
import os
import sys

# This is a conceptual script to demonstrate the AI content generation workflow.
# In a real-world scenario, this script would use the Gemini API to generate content.

def generate_content_from_spec(spec_path, output_path, default_prompt):
    """
    Reads a module specification, and for each concept, generates a markdown section.
    """
    try:
        with open(spec_path, 'r') as f:
            spec = yaml.safe_load(f)
    except FileNotFoundError:
        print(f"Error: Specification file not found at {spec_path}")
        sys.exit(1)

    module_name = spec.get("name", "Unnamed Module")
    concepts = spec.get("concepts", [])
    
    # Start with the module title
    generated_content = f"# {module_name}\n\n"

    print(f"Generating content for module: {module_name}")

    # For each concept, generate a section
    for concept in concepts:
        print(f" - Generating section for concept: {concept}")
        # In a real script, you would call the Gemini API here.
        # For this placeholder, we'll just create a simple section.
        
        # Replace placeholder in the prompt
        prompt = default_prompt.replace("{{concept}}", concept)
        
        # This is where the AI call would happen.
        # ai_response = call_gemini_api(prompt) 
        
        # Placeholder response:
        ai_response = f"## {concept}\n\nThis section explains the concept of **{concept}** in ROS 2.\n\n"
        ai_response += f"```python\n# Code example for {concept}\nprint('Hello from {concept}')\n```\n\n"
        
        generated_content += ai_response

    # Ensure the output directory exists
    output_dir = os.path.dirname(output_path)
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    # Write the generated content to the output file
    with open(output_path, 'w') as f:
        f.write(generated_content)
        
    print(f"\nSuccessfully generated content at: {output_path}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python generate_content.py <path_to_spec.yaml> <output_path.md>")
        sys.exit(1)
        
    spec_file = sys.argv[1]
    output_file = sys.argv[2]
    
    # Load the default prompt from the ai-prompts spec
    try:
        with open('spec/ai-prompts.spec.yaml', 'r') as f:
            prompt_spec = yaml.safe_load(f)
            default_prompt = prompt_spec.get("default_prompt", "Write about {{concept}}.")
    except FileNotFoundError:
        print("Error: ai-prompts.spec.yaml not found. Using a basic default prompt.")
        default_prompt = "Write a section about the following concept: {{concept}}."

    generate_content_from_spec(spec_file, output_file, default_prompt)
