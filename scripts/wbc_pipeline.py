print("AI-based WBC Analyzer Pipeline Started")

image_result = "Abnormal WBC detected"
baseline_result = "Abnormal"

if image_result == "Abnormal WBC detected" and baseline_result == "Abnormal":
    print("Final Result: MODERATE to HIGH RISK")
else:
    print("Final Result: NORMAL")

print("Pipeline execution completed")