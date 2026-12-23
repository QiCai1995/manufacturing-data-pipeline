import pandas as pd
import numpy as np
from pathlib import Path

# Initialize reproducible random generator
rng = np.random.default_rng(42)

# ==========================================
# 1. Generate Product Master Dataset
# ==========================================

products = pd.DataFrame({
    "product_id": [
        "P001", "P002", "P003", "P004", "P005"
    ],

    "product_name": [
        "100G Optical Module",
        "200G Optical Module",
        "400G Optical Module",
        "800G Optical Module",
        "1.6T Optical Module"
    ],

    "product_family": [
        "Legacy",
        "Legacy",
        "High Speed",
        "High Speed",
        "Next Generation"
    ],

    "data_rate_gbps": [
        100, 200, 400, 800, 1600
    ],

    "wavelength_nm": [
        1310, 1310, 1310, 1310, 1310
    ],

    "channel_count": [
        4, 4, 4, 8, 8
    ],

    "form_factor": [
        "QSFP28",
        "QSFP56",
        "QSFP-DD",
        "OSFP",
        "OSFP"
    ],

    "revision": [
        "C", "B", "B", "A", "A"
    ],

    "release_date": [
        "2021-03-15",
        "2022-06-01",
        "2023-09-12",
        "2025-02-10",
        "2025-12-01"
    ],

    "lifecycle_status": [
        "Phase Out",
        "Active",
        "Active",
        "Active",
        "Pilot"
    ]
})

# Convert release dates to datetime
products["release_date"] = pd.to_datetime(
    products["release_date"]
)

# ==========================================
# 2. Data Quality Validation
# ==========================================

# Verify primary key uniqueness
assert products["product_id"].is_unique

# Verify no missing values
assert products.notnull().all().all()

# Verify positive numerical values
assert (products["data_rate_gbps"] > 0).all()
assert (products["wavelength_nm"] > 0).all()
assert (products["channel_count"] > 0).all()

# Verify valid lifecycle categories
valid_statuses = [
    "Active", "Pilot", "Phase Out", "Discontinued"
]

assert products["lifecycle_status"].isin(
    valid_statuses
).all()

# ==========================================
# 3. Export Product Master Dataset
# ==========================================

project_root = Path(__file__).resolve().parent.parent

reference_dir = project_root / "data" / "raw" / "reference"

reference_dir.mkdir(parents=True, exist_ok=True)

output_file = reference_dir / "products.csv"

products.to_csv(output_file, index=False)

# ==========================================
# 4. Display Results
# ==========================================

print("\nProduct master dataset:")
print(products.to_string(index=False))

print("\nDataset dimensions:", products.shape)
print("Data quality validation: PASSED")
print("File saved to:", output_file)


# ==========================================
# 5. Generate Product Specifications Dataset
# ==========================================

# Define fictional engineering specifications
# Format: measurement, unit, target, LSL, USL, stage

spec_definitions = {

    "P001": [
        ("Optical Power", "dBm", 3.5, 2.5, 4.5, "Final Test"),
        ("Insertion Loss", "dB", 1.0, 0.0, 2.0, "Assembly"),
        ("Extinction Ratio", "dB", 6.0, 4.0, 8.0, "Final Test"),
        ("Operating Current", "mA", 100, 80, 120, "Final Test"),
        ("Alignment Offset", "um", 0.0, -2.0, 2.0, "Alignment")
    ],

    "P002": [
        ("Optical Power", "dBm", 3.0, 2.0, 4.0, "Final Test"),
        ("Insertion Loss", "dB", 1.2, 0.0, 2.5, "Assembly"),
        ("Extinction Ratio", "dB", 6.5, 4.5, 8.5, "Final Test"),
        ("Operating Current", "mA", 150, 120, 180, "Final Test"),
        ("Alignment Offset", "um", 0.0, -1.8, 1.8, "Alignment")
    ],

    "P003": [
        ("Optical Power", "dBm", 4.0, 3.0, 5.0, "Final Test"),
        ("Insertion Loss", "dB", 1.5, 0.0, 3.0, "Assembly"),
        ("Extinction Ratio", "dB", 7.0, 5.0, 9.0, "Final Test"),
        ("Operating Current", "mA", 200, 160, 240, "Final Test"),
        ("Alignment Offset", "um", 0.0, -1.5, 1.5, "Alignment")
    ],

    "P004": [
        ("Optical Power", "dBm", 2.5, 1.5, 3.5, "Final Test"),
        ("Insertion Loss", "dB", 1.5, 0.0, 3.0, "Assembly"),
        ("Extinction Ratio", "dB", 7.5, 5.5, 9.5, "Final Test"),
        ("Operating Current", "mA", 300, 240, 360, "Final Test"),
        ("Alignment Offset", "um", 0.0, -1.2, 1.2, "Alignment")
    ],

    "P005": [
        ("Optical Power", "dBm", 5.0, 4.0, 6.0, "Final Test"),
        ("Insertion Loss", "dB", 1.8, 0.0, 3.5, "Assembly"),
        ("Extinction Ratio", "dB", 8.0, 6.0, 10.0, "Final Test"),
        ("Operating Current", "mA", 400, 320, 480, "Final Test"),
        ("Alignment Offset", "um", 0.0, -1.0, 1.0, "Alignment")
    ]
}

# Convert specification definitions into records

spec_records = []

spec_counter = 1

for product_id, specifications in spec_definitions.items():

    for measurement, unit, target, lsl, usl, stage in specifications:

        spec_records.append({
            "spec_id": f"S{spec_counter:03d}",
            "product_id": product_id,
            "measurement_type": measurement,
            "unit": unit,
            "target_value": target,
            "lsl": lsl,
            "usl": usl,
            "test_stage": stage
        })

        spec_counter += 1

# Create DataFrame
product_specs = pd.DataFrame(spec_records)

# ==========================================
# 6. Data Quality Validation
# ==========================================

# Primary key uniqueness
assert product_specs["spec_id"].is_unique

# No missing values
assert product_specs.notnull().all().all()

# Foreign key integrity
assert product_specs["product_id"].isin(
    products["product_id"]
).all()

# Valid specification limits
assert (
    product_specs["lsl"] < product_specs["usl"]
).all()

# Target value must be within specification
assert (
    product_specs["target_value"].between(
        product_specs["lsl"],
        product_specs["usl"]
    )
).all()

# No duplicate product and measurement combinations
assert not product_specs.duplicated(
    subset=["product_id", "measurement_type"]
).any()

# Every product has five specifications
assert product_specs.groupby("product_id").size().eq(5).all()
assert set(product_specs["product_id"]) == set(products["product_id"])

# ==========================================
# 7. Export Product Specifications
# ==========================================

spec_output_file = reference_dir / "product_specs.csv"

product_specs.to_csv(
    spec_output_file,
    index=False
)

print("\nProduct specifications dataset:")
print(product_specs.to_string(index=False))

print("\nDataset dimensions:", product_specs.shape)
print("Data quality validation: PASSED")
print("File saved to:", spec_output_file)

# ==========================================
# 8. Generate Machine Master Dataset
# ==========================================

machines = pd.DataFrame({

    "machine_id": [
        f"M{i:03d}" for i in range(1, 11)
    ],

    "machine_name": [
        "Aligner 01",
        "Aligner 02",
        "Aligner 03",
        "Assembly Station 01",
        "Assembly Station 02",
        "Assembly Station 03",
        "Test Station 01",
        "Test Station 02",
        "Test Station 03",
        "Test Station 04"
    ],

    "machine_type": (
        ["Optical Aligner"] * 3 +
        ["Assembly Equipment"] * 3 +
        ["Performance Tester"] * 4
    ),

    "production_line": [
        "Line A", "Line B", "Line C",
        "Line A", "Line B", "Line C",
        "Line A", "Line B", "Line C",
        "Line C"
    ],

    "test_stage": (
        ["Alignment"] * 3 +
        ["Assembly"] * 3 +
        ["Final Test"] * 4
    ),

    "installation_date": [
        "2022-01-15",
        "2023-03-10",
        "2024-06-20",
        "2022-05-12",
        "2023-08-15",
        "2024-09-01",
        "2022-07-10",
        "2023-11-20",
        "2024-10-05",
        "2025-12-01"
    ],

    "last_calibration_date": [
        "2026-05-10",
        "2026-05-15",
        "2026-05-20",
        "2026-05-12",
        "2026-05-18",
        "2026-05-22",
        "2026-05-08",
        "2026-05-14",
        "2026-05-19",
        "2026-05-25"
    ],

    "machine_status": [
        "Operational",
        "Operational",
        "Operational",
        "Operational",
        "Operational",
        "Operational",
        "Operational",
        "Operational",
        "Operational",
        "Operational"
    ]
})

# Convert date columns

machines["installation_date"] = pd.to_datetime(
    machines["installation_date"]
)

machines["last_calibration_date"] = pd.to_datetime(
    machines["last_calibration_date"]
)

# ==========================================
# 9. Data Quality Validation
# ==========================================

# Primary key uniqueness
assert machines["machine_id"].is_unique

# No missing values
assert machines.notnull().all().all()

# Calibration must occur after installation
assert (
    machines["last_calibration_date"] >=
    machines["installation_date"]
).all()

# Verify supported manufacturing stages
assert machines["test_stage"].isin(
    product_specs["test_stage"]
).all()

# Verify every required stage has equipment
assert set(product_specs["test_stage"]).issubset(
    set(machines["test_stage"])
)

# ==========================================
# 10. Export Machine Master Dataset
# ==========================================

machine_output_file = reference_dir / "machines.csv"

machines.to_csv(
    machine_output_file,
    index=False
)

print("\nMachine master dataset:")
print(machines.to_string(index=False))

print("\nDataset dimensions:", machines.shape)
print("Data quality validation: PASSED")
print("File saved to:", machine_output_file)


# ==========================================
# 11. Generate Operator Master Dataset
# The operator master dataset represents manufacturing technicians responsible for operating equipment and performing production tests.

# ==========================================

num_operators = 20

experience = rng.integers(

    1, 11, size=num_operators
)

operators = pd.DataFrame({

    "operator_id": [
        f"OP{i:03d}"
        for i in range(1, num_operators + 1)
    ],

    "shift": [
        ["Morning", "Afternoon", "Night"][i % 3]
        for i in range(num_operators)
    ],

    "production_line": [
        ["Line A", "Line B", "Line C"][(i // 3) % 3]
        for i in range(num_operators)
    ],

    "experience_years": experience,

    "skill_level": np.select(
        [
            experience <= 2,
            experience <= 5
        ],
        [
            "Junior",
            "Intermediate"
        ],
        default="Senior"
    ),

    "hire_date": (
        pd.Timestamp("2026-06-01") -
        pd.to_timedelta(experience * 365, unit="D")
    ),

    "operator_status": ["Active"] * num_operators
})

# ==========================================
# 12. Data Quality Validation
# ==========================================

assert operators["operator_id"].is_unique

assert operators.notnull().all().all()

assert (operators["experience_years"] >= 0).all()

assert operators["production_line"].isin(
    machines["production_line"]
).all()

# Verify every line has operators on every shift

assert len(
    operators.groupby(["production_line", "shift"])
) == 9

# ==========================================
# 13. Export Operator Master Dataset
# ==========================================

operator_output_file = reference_dir / "operators.csv"

operators.to_csv(
    operator_output_file,
    index=False
)

print("\nOperator master dataset:")
print(operators.to_string(index=False))

print("\nDataset dimensions:", operators.shape)
print("Data quality validation: PASSED")
print("File saved to:", operator_output_file)

# ==========================================
# 14. Generate Production Test Dataset
# ==========================================

# Start small for development
num_units = 20000

# Change to 20000 for the full dataset

start_date = pd.Timestamp("2026-06-01")
end_date = pd.Timestamp("2026-12-01")

total_seconds = int(
    (end_date - start_date).total_seconds()
)

# Product-specific process variation
# Expressed as a fraction of specification width

process_variation = {
    "P001": 0.20,
    "P002": 0.22,
    "P003": 0.24,
    "P004": 0.27,
    "P005": 0.32
}

# Manufacturing stage sequence

stage_order = {
    "Alignment": 1,
    "Assembly": 2,
    "Final Test": 3
}

production_records = []

test_counter = 1

# Pre-group specifications and equipment
# to avoid repeatedly filtering DataFrames

specs_by_product = {
    pid: group.assign(
        stage_order=group["test_stage"].map(stage_order)
    ).sort_values("stage_order").to_dict("records")
    for pid, group in product_specs.groupby("product_id")
}

machines_by_stage_line = {
    key: group["machine_id"].tolist()
    for key, group in machines.groupby(
        ["test_stage", "production_line"]
    )
}

operators_by_line_shift = {
    key: group["operator_id"].tolist()
    for key, group in operators.groupby(
        ["production_line", "shift"]
    )
}

# Determine shift from timestamp

def get_shift(timestamp):

    hour = timestamp.hour

    if 6 <= hour < 14:
        return "Morning"

    elif 14 <= hour < 22:
        return "Afternoon"

    else:
        return "Night"


# Generate measurements for each physical unit

for i in range(1, num_units + 1):

    serial_number = f"SN{i:07d}"

    product_id = rng.choice(
        products["product_id"].to_numpy()
    )

    production_line = rng.choice(
        ["Line A", "Line B", "Line C"]
    )

    timestamp = start_date + pd.Timedelta(
        seconds=int(
            rng.integers(0, total_seconds - 3600)
        )
    )

    specifications = specs_by_product[product_id]

    for spec in specifications:

        test_stage = spec["test_stage"]

        machine_id = rng.choice(
            machines_by_stage_line[
                (test_stage, production_line)
            ]
        )

        shift = get_shift(timestamp)

        operator_id = rng.choice(
            operators_by_line_shift[
                (production_line, shift)
            ]
        )

        # Calculate measurement variation

        spec_width = spec["usl"] - spec["lsl"]

        standard_deviation = (
            spec_width *
            process_variation[product_id]
        )

        measured_value = round(
            rng.normal(
                loc=spec["target_value"],
                scale=standard_deviation
            ),
            4
        )

        # Loss, extinction ratio and current
        # cannot be negative in this simulation

        if spec["measurement_type"] in [
            "Insertion Loss",
            "Extinction Ratio",
            "Operating Current"
        ]:
            measured_value = max(0.0, measured_value)

        # Determine test result

        test_result = (
            "PASS"
            if spec["lsl"] <= measured_value <= spec["usl"]
            else "FAIL"
        )

        cycle_time = round(
            max(5, rng.normal(60, 15)),
            2
        )

        production_records.append({

            "test_id": f"T{test_counter:09d}",
            "serial_number": serial_number,
            "product_id": product_id,
            "spec_id": spec["spec_id"],
            "machine_id": machine_id,
            "operator_id": operator_id,
            "timestamp": timestamp,
            "measurement_type": spec["measurement_type"],
            "measured_value": measured_value,
            "unit": spec["unit"],
            "test_stage": test_stage,
            "production_line": production_line,
            "shift": shift,
            "cycle_time_sec": cycle_time,
            "test_attempt": 1,
            "test_result": test_result
        })

        test_counter += 1

        # Advance timestamp to the next measurement

        timestamp += pd.Timedelta(
            seconds=cycle_time
        )

# Create production DataFrame

production_tests = pd.DataFrame(
    production_records
)

print("\nInitial production dataset:")
print(production_tests.head())

print("\nInitial dataset dimensions:")
print(production_tests.shape)


# ==========================================
# 15. Generate Retest Records
# ==========================================

failed_tests = production_tests[
    production_tests["test_result"] == "FAIL"
]

retest_candidates = failed_tests.sample(
    frac=0.70,
    random_state=42
)

retest_records = []

spec_lookup = product_specs.set_index(
    "spec_id"
).to_dict("index")

for row in retest_candidates.to_dict("records"):

    spec = spec_lookup[row["spec_id"]]

    retest = row.copy()

    retest["test_id"] = f"T{test_counter:09d}"

    retest["test_attempt"] = 2

    # Simulate retesting after initial measurement

    retest["timestamp"] += pd.Timedelta(
        minutes=int(rng.integers(5, 31))
    )

    # Reassign shift and operator if necessary

    retest["shift"] = get_shift(
        retest["timestamp"]
    )

    retest["operator_id"] = rng.choice(
        operators_by_line_shift[
            (
                retest["production_line"],
                retest["shift"]
            )
        ]
    )

    # Assume rework reduces process variation

    standard_deviation = (
        spec["usl"] - spec["lsl"]
    ) * 0.18

    retest["measured_value"] = round(
        rng.normal(
            spec["target_value"],
            standard_deviation
        ),
        4
    )

    if retest["measurement_type"] in [
        "Insertion Loss",
        "Extinction Ratio",
        "Operating Current"
    ]:
        retest["measured_value"] = max(
            0.0, retest["measured_value"]
        )

    retest["test_result"] = (
        "PASS"
        if spec["lsl"] <= retest["measured_value"] <= spec["usl"]
        else "FAIL"
    )

    retest["cycle_time_sec"] = round(
        max(5, rng.normal(75, 20)),
        2
    )

    retest_records.append(retest)

    test_counter += 1

# Combine initial tests and retests

production_tests = pd.concat(
    [
        production_tests,
        pd.DataFrame(retest_records)
    ],
    ignore_index=True
)

print("\nNumber of retests:", len(retest_records))

print("Dataset after retests:")
print(production_tests.shape)

# ==========================================
# 16. Validate Clean Production Dataset
# ==========================================

assert production_tests["test_id"].is_unique

assert production_tests.notnull().all().all()

# Validate foreign keys

assert production_tests["product_id"].isin(
    products["product_id"]
).all()

assert production_tests["spec_id"].isin(
    product_specs["spec_id"]
).all()

assert production_tests["machine_id"].isin(
    machines["machine_id"]
).all()

assert production_tests["operator_id"].isin(
    operators["operator_id"]
).all()

# Validate test results

assert production_tests["test_result"].isin(
    ["PASS", "FAIL"]
).all()

# Validate cycle time

assert (
    production_tests["cycle_time_sec"] > 0
).all()

# Validate specification-product relationship

expected_products = production_tests["spec_id"].map(
    product_specs.set_index("spec_id")["product_id"]
)

assert production_tests["product_id"].eq(
    expected_products
).all()

# Validate equipment-stage relationship

expected_stages = production_tests["machine_id"].map(
    machines.set_index("machine_id")["test_stage"]
)

assert production_tests["test_stage"].eq(
    expected_stages
).all()

print("\nClean production data validation: PASSED")

# ==========================================
# 17. Introduce Raw Data Quality Issues
# ==========================================

raw_production_tests = production_tests.copy()

# Introduce 3% missing measurements

missing_indices = raw_production_tests.sample(
    frac=0.03,
    random_state=42
).index

raw_production_tests.loc[
    missing_indices,
    "measured_value"
] = np.nan

# Remove corresponding result

raw_production_tests.loc[
    missing_indices,
    "test_result"
] = None

# Introduce 2% duplicate records

duplicate_records = raw_production_tests.sample(
    frac=0.02,
    random_state=43
)

raw_production_tests = pd.concat(
    [
        raw_production_tests,
        duplicate_records
    ],
    ignore_index=True
)

# Shuffle the raw dataset

raw_production_tests = raw_production_tests.sample(
    frac=1,
    random_state=42
).reset_index(drop=True)

print("\nRaw production data summary:")

print(
    "Total records:",
    len(raw_production_tests)
)

print(
    "Missing measurements:",
    raw_production_tests["measured_value"].isna().sum()
)

print(
    "Duplicate test IDs:",
    raw_production_tests["test_id"].duplicated().sum()
)
# ==========================================
# 18. Export Monthly Production Data
# ==========================================

production_dir = (
    project_root /
    "data" /
    "raw" /
    "production_tests"
)

production_dir.mkdir(
    parents=True,
    exist_ok=True
)

# Create temporary monthly grouping column

raw_production_tests["year_month"] = (
    raw_production_tests["timestamp"]
    .dt.strftime("%Y-%m")
)

# Export each month as a separate CSV

for month, monthly_data in raw_production_tests.groupby(
    "year_month"
):

    output_file = (
        production_dir /
        f"production_tests_{month}.csv"
    )

    monthly_data.drop(
        columns=["year_month"]
    ).to_csv(
        output_file,
        index=False
    )

    print(
        f"Saved {output_file.name}: "
        f"{len(monthly_data)} records"
    )

print("\nSynthetic data generation completed!")



