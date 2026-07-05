from preprocessing.preprocess import DataPreprocessor

FILE_PATH = "dataset/retail_sales.csv"

OUTPUT_PATH = "dataset/clean_retail_sales.csv"


preprocessor = DataPreprocessor(FILE_PATH)

preprocessor.load_data()

preprocessor.basic_info()

preprocessor.clean_data()

preprocessor.feature_engineering()

preprocessor.save_clean_data(OUTPUT_PATH)