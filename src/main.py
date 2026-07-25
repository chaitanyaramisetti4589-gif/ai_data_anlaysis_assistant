import prompt_builder
import csv_reader
import analyzer
try:
    print("Enter the path:")
    path=input()
    dataframe=csv_reader.csv_reading(path)
    summary=analyzer.analyzer(dataframe)
    print("============================================")
    print("🤖 AI Data Analysis Assistant")
    print("============================================")
    print("\n")
    print("Dataset Loaded:")
    print(path.split('/')[2])
    print("\n")
    print("Rows: ",len(dataframe))
    print("Columns: ",len(dataframe.columns))
    print("\n")
    print("Enter Question:")
    question=input()
    print("\n")
    print("Answer:")
    answer=prompt_builder.prompt(question,summary)
    print(answer)
    with open('history.txt','a') as file:
        file.write(f"Question:{question}\n")
        file.write(f"Answer:{answer}\n")
    while(True):
        print("Enter another question(Type 'exit' to exit):")
        question=input()
        if question=="exit":
            break
        print("\n")
        answer=prompt_builder.prompt(question,summary)
        print(answer)
        with open('history.txt','a') as file:
            file.write(f"Question:{question}\n")
            file.write(f"Answer:{answer}\n")
    print("=============================================")

except Exception as e:
    print("Error:",e)