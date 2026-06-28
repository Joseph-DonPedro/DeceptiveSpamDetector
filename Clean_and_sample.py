import pandas as pd
import os

def extract_exactly_25k():
    # Set paths based on your clean folder setup
    input_path = os.path.join('Data', 'AI_Human.csv')
    output_path = os.path.join('Data', 'AI_vs_Human_25k.csv')
    
    print(f"🔄 Opening the raw dataset from: {input_path}")
    
    if not os.path.exists(input_path):
        print(f"❌ ERROR: Can't find '{input_path}'. Ensure 'AI_Human.csv' is saved inside the 'data' folder!")
        return

    # 1. Read the raw file
    df = pd.read_csv(input_path)
    
    # 2. Basic cleanup (remove blank lines or exact duplicate essays)
    df = df.dropna(subset=['text'])
    df = df.drop_duplicates(subset=['text'])
    
    # 3. Separate into Human (0) and AI (1) pools
    # (The Kaggle dataset uses 'generated' column where 0=Human, 1=AI)
    df['generated'] = df['generated'].astype(int)
    human_pool = df[df['generated'] == 0]
    ai_pool = df[df['generated'] == 1]
    
    print(f"📊 Total available clean rows -> Human: {len(human_pool)} | AI: {len(ai_pool)}")
    
    # Check to make sure we have enough data
    if len(human_pool) < 12500 or len(ai_pool) < 12500:
        print("❌ ERROR: The dataset doesn't contain enough rows to extract 12.5k of each class.")
        return

    print("⚖️ Pulling exactly 12,500 Human samples and 12,500 AI samples...")
    # 4. Take random samples of exactly 12,500 rows from each class
    # (random_state=42 ensures that if you re-run it, you get the exact same split)
    human_sampled = human_pool.sample(n=12500, random_state=42)
    ai_sampled = ai_pool.sample(n=12500, random_state=42)
    
    # 5. Merge the subsets together
    final_df = pd.concat([human_sampled, ai_sampled])
    
    # 6. Shuffle them completely so they aren't grouped by class
    final_df = final_df.sample(frac=1, random_state=42).reset_index(drop=True)
    
    # 7. Rename columns to match your 'train_models.py' naming standards
    final_df = final_df.rename(columns={'text': 'review_text', 'generated': 'is_ai'})
    
    # 8. Save the finished output to your data folder
    final_df.to_csv(output_path, index=False)
    
    print("\n🎉 Done!")
    print(f"💾 File saved successfully as: {output_path}")
    print(f"📈 Verified total rows: {len(final_df)} ({final_df['is_ai'].value_counts()[0]} Human / {final_df['is_ai'].value_counts()[1]} AI)")

if __name__ == "__main__":
    extract_exactly_25k()