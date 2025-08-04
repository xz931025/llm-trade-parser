# LLM Trade Parser

LLM Trade Parser is a Python application designed to extract and process trade records from various file formats, including PDF, CSV, and Excel. It utilizes a local model (Ollama) to analyze the data and provide insights.

## Project Structure

```
llm-trade-parser/
├── app.py                    # Main entry point providing API endpoints
├── llm_parser.py             # Handles prompts to the local model
├── file_reader.py            # Reads and processes trade data from files
├── prompt_template.txt       # Template for extracting trade records
├── requirements.txt          # Project dependencies
└── samples/
    └── sample.pdf            # Sample trade record file
```

## Installation

To set up the project, clone the repository and install the required dependencies:

```bash
git clone <repository-url>
cd llm-trade-parser
pip install -r requirements.txt
```

## Usage

1. Start the application by running the main entry point:

   ```bash
   python app.py
   ```

2. Use the provided API endpoints to interact with the trade parser functionality.

## Customization

- Modify the `prompt_template.txt` file to customize the prompts sent to the local model.
- Replace the `samples/sample.pdf` file with your own trade records for testing.

## Dependencies

The project requires the following Python libraries:

- List the libraries and their versions in `requirements.txt`.

## Contributing

Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License

This project is licensed under the MIT License. See the LICENSE file for more details.