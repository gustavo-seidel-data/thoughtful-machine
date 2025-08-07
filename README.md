# Package Classification System

This project classifies packages based on their dimensions (volume) and mass, determining if they are:
- **STANDARD**: Regular packages
- **SPECIAL**: Bulky or heavy packages
- **REJECTED**: Packages that are both bulky and heavy

## 📦 Technical Specifications

### Measurement Units
- **Dimensions**: Centimeters (cm) - width, height, length
- **Mass**: Kilograms (kg)

### Classification Criteria
| Category   | Condition                          | Description                  |
|------------|-----------------------------------|-----------------------------|
| `REJECTED` | Volume ≥ 1m³ **AND** mass ≥ 20kg  | Oversized and overweight     |
| `SPECIAL`  | Volume ≥ 1m³ **OR** mass ≥ 20kg   | Either bulky or heavy        |
| `STANDARD` | Volume < 1m³ **AND** mass < 20kg  | Regular package             |

*Note: 1m³ = 1,000,000 cm³ (100cm × 100cm × 100cm)*

## 🚀 How to Use

### Prerequisites
- Python 3.x installed
- No additional libraries required

### Running the Program
1. Clone the repository:
    ```
    git clone [REPO_URL]
    cd project-folder
    ```

2. Execute the classifier:
    ```
    python sort.py
    ```

3. Enter measurements when prompted:
    ```
    Enter width (cm): 50
    Enter height (cm): 60
    Enter length (cm): 40
    Enter mass (kg): 15
    ```
📦 Result: STANDARD (Volume: 120000 cm³, Mass: 15 kg) 

Key features:
1. **Clear unit specifications** - All inputs explicitly in cm and kg
