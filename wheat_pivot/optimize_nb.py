import nbformat
import os

def clear_notebook_outputs(notebook_path):
    print(f"Loading notebook: {notebook_path}")
    try:
        with open(notebook_path, 'r', encoding='utf-8') as f:
            nb = nbformat.read(f, as_version=4)
        
        # Clear outputs and execution counts
        for cell in nb.cells:
            if cell.cell_type == 'code':
                cell.outputs = []
                cell.execution_count = None
            # Also clear any large metadata if exists
            if 'metadata' in cell:
                cell.metadata = {}
        
        # Clear notebook level metadata that might be bulky
        nb.metadata = {
            "kernelspec": {
                "display_name": "Python 3",
                "language": "python",
                "name": "python3"
            },
            "language_info": {
                "codemirror_mode": {
                    "name": "ipython",
                    "version": 3
                },
                "file_extension": ".py",
                "mimetype": "text/x-python",
                "name": "python",
                "nbconvert_exporter": "python",
                "pygments_lexer": "ipython3",
                "version": "3.10.0"
            }
        }
            
        with open(notebook_path, 'w', encoding='utf-8') as f:
            nbformat.write(nb, f)
            
        new_size = os.path.getsize(notebook_path)
        print(f"All outputs cleared. New size: {new_size/1024:.2f} KB")
        return True
    except Exception as e:
        print(f"Error: {e}")
        return False

if __name__ == "__main__":
    nb_path = r"e:\AI_Chilla\AI_CHILLA_2026\Kaggle_datasets\wheat_pivot\wheat_analysis.ipynb"
    clear_notebook_outputs(nb_path)
