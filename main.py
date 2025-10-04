import pandas as pd
import matplotlib.pyplot as plt import seaborn as sns
import plotly.express as px import numpy as np
from sklearn.model_selection import train_test_split from sklearn.linear_model import LogisticRegression from sklearn.ensemble
import RandomForestClassifier
from sklearn.metricsimport accuracy_score, classification_report, confusion_matrix
from sklearn.metricsimport precision_score, recall_score, f1_score, accuracy_score, confusion_matrix


url=r'C:\Users\USER\Downloads\Supply chain logisitcs problem.xlsx' df=pd.read_excel(url)

print("Head is :\n",df.head())
print("Tail is:\n",df.tail()) 
print("Describe is:\n",df.describe()) num_rows, num_columns = df.shape 
print("Number of rows:", num_rows)
print("Number of columns:", num_columns)
null_data=df.isnull() 
null_counts=null_data.sum()
print(null_counts)
df=pd.read_excel(url)
null_values=df.isnull().sum() 
if null_values.sum()>0:
    df.fillna(dataset.mean(),inplace=True)
    print("imputed dataset:") 
print(df.head())
null_values = df.isnull().sum()
if null_values.sum() > 0:
    df.dropna(inplace=True)
print("Cleaned dataset:") 
print(df.head())

# Load the Excel file supply_chain_data =
pd.read_excel(url) # Check the column names
print(supply_chain_data.columns)

# Define the column names index_column
= 'Order ID' pivot_column = 'Origin Port'
value_column = 'Unit quantity'

# Check if the columns exist
if index_column in supply_chain_data.columns and pivot_column in supply_chain_data.columns and value_column
in supply_chain_data.columns:

# Perform the pivot operation
reshaped_data = pd.pivot_table(supply_chain_data, index=index_column, columns=pivot_column,
values=value_column)
print(reshaped_data) else:
print("One or more columns do not exist in the DataFrame.") 

# Load the Excel file into a DataFrame
supply_chain_data = pd.read_excel(url) 

#Transpose the DataFrame
transposed_data = supply_chain_data.transpose() 

# Display the
transposed DataFrame print(transposed_data)
# Load the Excel file into a DataFrame
supply_chain_data = pd.read_excel(url) 

#Transpose the DataFrame
transposed_data = supply_chain_data.transpose()

# Display the transposed DataFrame 
print(transposed_data)

# Load the Excel files into DataFrames data1 =
pd.read_excel(url)
data2 = pd.read_excel(url)
# Combine the DataFrames using concat

combined_data = pd.concat([data1, data2], ignore_index=True) 

# Display the combined DataFrame
print(combined_data)
supply_chain_data = pd.read_excel(url)summary_statistics =  supply_chain_data.describe()
categorical_variables = ['Service Level', 'Carrier', 'Plant Code', 'Customer'] 
for variable in categorical_variables:
print("\nDistribution of", variable) 
print(supply_chain_data[variable].value_counts())
numerical_variables = ['Weight', 'Unit quantity', 'Ship Late Day count', 'TPT']
for variable in numerical_variables: 
  print("\nSummary Statistics for", variable) 
  print(supply_chain_data[variable].describe())
plt.hist(supply_chain_data['Weight'], bins=20) 
plt.title('Distribution of Weight') 
plt.xlabel('Weight')
plt.ylabel('Frequency') 
plt.show()

# Load the Excel file into a DataFrame supply_chain_data =
pd.read_excel(url)

# Choose two numerical variablesfor bivariate analysis 
variable1 = 'Weight'
variable2 = 'Unit quantity'

# Scatter plot between the two numerical variables 
plt.figure(figsize=(8, 6))
sns.scatterplot(data=supply_chain_data, x=variable1, y=variable2) 
plt.title(f'Scatter Plot: {variable1} vs {variable2}') 
plt.xlabel(variable1)
plt.ylabel(variable2) 
plt.show()

# Alternatively, you can calculate the correlation coefficient between the two variables
correlation_coefficient = supply_chain_data[variable1].corr(supply_chain_data[variable2])
print(f"Correlation coefficient between {variable1} and {variable2}:{correlation_coefficient}")

# Load the Excel file into a DataFrame
supply_chain_data = pd.read_excel(url) 

# Pairwise scatter plot matrix 
sns.pairplot(supply_chain_data)
plt.show()

# Load the Excel file into a DataFrame
supply_chain_data = pd.read_excel(url) 

# Group the data by Customer
user_profiles = supply_chain_data.groupby('Customer').agg({ 'Order ID':
'nunique', # Count of unique orders
'Unit quantity': 'sum', # Total quantity ordered 
'TPT': 'mean', #Average Time to Process (TPT) 
'Weight': 'sum', # Total weight ordered
'Service Level': lambda x: x.mode()[0], # Most frequent Service Level 
'Plant Code': lambda x:x.mode()[0]# Most frequent Plant Code 
'Destination Port': lambda x: x.mode()[0] # Most frequent Destination Port
})

# Rename columns for clarity
user_profiles.rename(columns={
'Order ID': 'Total Orders',
'Unit quantity': 'Total Quantity Ordered', 'TPT': 'Average TPT',
'Weight': 'Total Weight Ordered',
'Service Level': 'Preferred Service Level', 'Plant Code': 'Preferred
Plant Code', 'Destination Port': 'Preferred Destination Port'
}, inplace=True)

# Display the constructed user profiles print(user_profiles)
supply_chain_data = pd.read_excel(url)
supply_chain_data['Order Date'] = pd.to_datetime(supply_chain_data['Order Date'])
supply_chain_data['Day of Week'] = supply_chain_data['Order Date'].dt.dayofweek
supply_chain_data['Time of Day'] = supply_chain_data['Order Date'].dt.hour user_behavior_by_dayofweek = supply_chain_data.groupby('Day of Week').agg({'Order ID': 'count', # Count of orders
'Unit quantity': 'sum',  # Total quantity ordered 
'Weight': 'sum' })
user_behavior_by_timeofday = supply_chain_data.groupby('Time of Day').agg({ 'Order ID': 'count', #Count of orders
'Unit quantity': 'sum', # Total quantity ordered 
'Weight': 'sum'})  #Total weight ordered
print("User Behavior by Day of Week:")
print(user_behavior_by_dayofweek) print("\nUser Behavior by Time of Day:")
print(user_behavior_by_timeofday)

# Load the dataset
df = pd.read_excel(url)

# Univariate Visualizations
# Histograms for numerical variables
numerical_variables = ['Unit quantity', 'Weight', 'Ship ahead day count', 'Ship Late Day count']
for variable in numerical_variables: plt.figure(figsize=(8, 6))
plt.hist(df[variable], bins=20, color='skyblue', edgecolor='black') plt.title(f'Histogram of {variable}')
plt.xlabel(variable)
plt.ylabel('Frequency')
plt.grid(True) 
plt.show()

# Bar charts for categorical variables
categorical_variables = ['Service Level', 'Carrier', 'Plant Code', 'Customer'] for variable in
categorical_variables: plt.figure(figsize=(8, 6)) df[variable].value_counts().plot(kind='bar',color='salmon') 
plt.title(f'Bar Chart of {variable}')
plt.xlabel(variable) 
plt.ylabel('Frequency')
plt.xticks(rotation=45, ha='right') 
plt.tight_layout()
plt.show()

# Load the dataset
df = pd.read_excel(url)

# Bivariate Visualizations
# Scatter plots for two numerical variables plt.figure(figsize=(8, 6))
sns.scatterplot(data=df, x='Weight', y='Unit quantity', color='skyblue') 
plt.title('Scatter Plot: Weight vs Unit quantity')
plt.xlabel('Weight') 
plt.ylabel('Unit quantity') 
plt.grid(True)
plt.show()

# Box plots for a numerical variable across different categories categorical_variable = 'Service Level'
numerical_variable = 'Unit quantity' 
plt.figure(figsize=(10, 6))
sns.boxplot(data=df, x=categorical_variable, y=numerical_variable, hue=categorical_variable, palette='pastel', legend=False)
plt.title(f'Box Plot: {numerical_variable} across {categorical_variable}') 
plt.xlabel(categorical_variable)
plt.ylabel(numerical_variable) plt.xticks(rotation=45,ha='right') 
plt.grid(True)
plt.show()

# Load the dataset
df = pd.read_excel(url)

# Multivariate Visualization
# Pair plots for pairwise relationships between multiple numerical variables numerical_variables = ['Unit quantity', 'Weight', 'Ship ahead day count', 'Ship Late Day count'] sns.pairplot(df[numerical_variables])
plt.suptitle('Pairwise Relationships between Numerical Variables', y=1.02) 
plt.show()

# Load the dataset
# Interactive Scatter Plot with tooltips
fig = px.scatter(df, x='Weight', y='Unit quantity', hover_name='Order ID', title='Interactive Scatter Plot: Weight vs Unit quantity') fig.update_traces(marker=dict(size=10))
fig.show()

# Load the dataset
data = pd.read_excel(url)

# Convert 'Order Date' to numeric features(Year, Month, Day) data['Year'] =
data['Order Date'].dt.year
data['Month'] = data['Order Date'].dt.month data['Day'] = data['Order Date'].dt.day

# Drop 'Order Date' column
data.drop('Order Date', axis=1, inplace=True)

# Handling categorical variables
categorical_columns = ['Origin Port', 'Carrier', 'Customer', 'Product ID', 'Plant Code', 'Destination Port']
data = pd.get_dummies(data, columns=categorical_columns)

# Split the data into features (X) and target variable (y)
X = data.drop('Service Level', axis=1) y = data['Service Level']

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Model training and evaluation 
# Logistic Regression
logistic_model = LogisticRegression(max_iter=1000)
logistic_model.fit(X_train, y_train) logistic_predictions =
logistic_model.predict(X_test)
logistic_accuracy = accuracy_score(y_test, logistic_predictions) 
print("Logistic Regression Accuracy:", logistic_accuracy) 
print("Logistic Regression Classification Report:")
print(classification_report(y_test, logistic_predictions, zero_division=1)) 
print("Logistic Regression Confusion Matrix:") 
print(confusion_matrix(y_test, logistic_predictions))

# Random Forest Classifier
rf_model = RandomForestClassifier()
rf_model.fit(X_train, y_train)rf_predictions = rf_model.predict(X_test)
rf_accuracy = accuracy_score(y_test, rf_predictions) 
print("Random Forest Classifier Accuracy:", rf_accuracy) 
print("Random Forest Classifier Classification Report:")
print(classification_report(y_test, rf_predictions,zero_division=1)) 
print("Random Forest Classifier Confusion Matrix:") 
print(confusion_matrix(y_test, rf_predictions))

# Model selection
# Select the model with the highest accuracy 
if logistic_accuracy > rf_accuracy:
    selected_model = logistic_model 
    print("Selected Model: Logistic Regression")
else:
    selected_model = rf_model
    print("Selected Model: Random Forest Classifier") # Load the dataset from an Excel file
df = pd.read_excel(url)

# Display basic information about the dataset 
print("Dataset Info:")
print(df.info())

# Create a target column 'ShippedLate'
df['ShippedLate'] = df['Ship Late Day count'].apply(lambda x: 1 if x > 0 else 0)

# Select relevant columns for training the model
selected_columns = ['Carrier', 'TPT', 'Service Level', 'Ship ahead day count', 'Plant Code', 'Weight']
X = df[selected_columns] y = df['ShippedLate']
# Convert categorical variables to dummy/indicator variables
X = pd.get_dummies(X)

# Split the dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train the Random Forest Classifier rf_classifier = RandomForestClassifier()
rf_classifier.fit(X_train, y_train)

# Predict on the test set
y_pred = rf_classifier.predict(X_test)

# Calculate accuracy metrics
accuracy = accuracy_score(y_test, y_pred) precision =
precision_score(y_test, y_pred) recall = recall_score(y_test,y_pred)
f1 = f1_score(y_test, y_pred)
conf_matrix = confusion_matrix(y_test, y_pred)

# Print the evaluation metrics
print("Accuracy:", accuracy)
print("Precision:", precision)
print("Recall:", recall) print("F1 Score:",f1)
print("Confusion Matrix:\n", conf_matrix)

# Calculate Intra-List Diversity
def calculate_entropy(recommendation_list): from
collections import Counter
item_counts = Counter(recommendation_list)
probabilities = [count/len(recommendation_list) for countin item_counts.values()]
entropy = -np.sum(probabilities * np.log2(probabilities))
return entropy
def intra_list_diversity(recommendation_lists):
    diversities = [calculate_entropy(recommendation_list) for recommendation_list in recommendation_lists]
    return np.mean(diversities)
def inter_list_diversity(recommendation_lists):
    all_items = [item for sublist in recommendation_lists for item in sublist] 
    return calculate_entropy(all_items)

# Group by 'Order ID' to create recommendation lists
recommendation_lists = df.groupby('Order ID')['Carrier'].apply(list).tolist()

# Calculate diversity metrics
intra_list_diversity_score = intra_list_diversity(recommendation_lists) inter_list_diversity_score = inter_list_diversity(recommendation_lists)
print("Intra-List Diversity Score:", intra_list_diversity_score) 
print("Inter-List Diversity Score:", inter_list_diversity_score) # Load the dataset from an Excel file
df = pd.read_excel(url)

# Display basic information about the dataset print("Dataset Info:")
print(df.info())

# Define a function to calculate Mean Reciprocal Rank (MRR) def
mean_reciprocal_rank(ranked_relevances):
mrr = 0.0
for ranks in ranked_relevances:
for idx, relevance in enumerate(ranks, start=1):
    if relevance == 1:
    mrr += 1.0 / idx break
return mrr / len(ranked_relevances)

# Define a function to calculate Normalized Discounted Cumulative Gain (NDCG) 
def ndcg_at_k(ranked_relevances, k):
    def dcg_at_k(r, k):
         r = np.asfarray(r)[:k] ifr.size:
        return np.sum(r / np.log2(np.arange(2, r.size + 2))) 
return 0.0
ndcg = 0.0
for ranks in ranked_relevances: 
    ideal_ranks = sorted(ranks, reverse=True)
    ndcg += dcg_at_k(ranks, k) / dcg_at_k(ideal_ranks, k) 
    return ndcg /len(ranked_relevances)
    
# Define a function to calculate Precision at K (P@K) 
def precision_at_k(ranked_relevances, k):
    precision = 0.0
    for ranksin ranked_relevances: precision += np.mean(ranks[:k])
    return precision / len(ranked_relevances)
    
# Example logic for evaluating carriers based on delivery performance df['On_Time'] = (df['Ship ahead day count'] >= 0) & (df['Ship Late Day count']== 0)
carrier_performance = df.groupby('Carrier')['On_Time'].mean().sort_values(ascending=False).reset_ind
ex()
# Create ranked relevance lists 
for each carrier (1 if on time, 0 otherwise) ranked_relevances = []
    for carrier in carrier_performance['Carrier']:
     relevance = df[df['Carrier'] == carrier]['On_Time'].astype(int).tolist() 
ranked_relevances.append(relevance)

# Calculate ranking metrics
mrr = mean_reciprocal_rank(ranked_relevances) ndcg = ndcg_at_k(ranked_relevances, k=5)
precision_k = precision_at_k(ranked_relevances, k=5)

# Print the calculated metrics
print(f"Mean Reciprocal Rank (MRR): {mrr:.4f}")
print(f"Normalized Discounted Cumulative Gain (NDCG@5): {ndcg:.4f}") 
print(f"Precision at 5 (P@5): {precision_k:.4f}")
# Save the ranking metrics to a new Excel file
metrics = {
'Metric': ['Mean Reciprocal Rank (MRR)', 
'Normalized Discounted Cumulative Gain (NDCG@5)',
'Precision at 5 (P@5)'],
'Value': [mrr, ndcg, precision_k]
}
metrics_df = pd.DataFrame(metrics)
metrics_df.to_excel('supply_chain_ranking_metrics.xlsx', index=False) 
print("Metrics have been saved to 'supply_chain_ranking_metrics.xlsx'") 

# Load the dataset from an Excel file
df = pd.read_excel(url)

# Display basic information about the dataset 
print("Dataset Info:")
print(df.info())

# Calculate the key metrics
# Order Fulfillment Rate: Percentage of orders completed on time
df['On_Time'] = (df['Ship ahead day count'] >= 0) & (df['Ship Late Day count']== 0) order_fulfillment_rate = df['On_Time'].mean() * 100

# Average Ship Ahead Day Count: Average days orders are shipped ahead of the schedule
average_ship_ahead_day_count = df['Ship ahead day count'].mean()

# Average Ship Late Day Count: Average days orders are shipped late 
average_ship_late_day_count = df['Ship Late Day count'].mean()

# Total Orders Processed 
total_orders = df.shape[0]

# Print the calculated metrics
print(f"Order Fulfillment Rate: {order_fulfillment_rate:.2f}%")
print(f"Average Ship Ahead Day
Count: {average_ship_ahead_day_count:.2f} days")
print(f"Average Ship Late Day Count: {average_ship_late_day_count:.2f} days") 
print(f"Total Orders Processed:{total_orders}")

# Save the metrics to a new Excel file metrics = {
'Metric': ['Order Fulfillment Rate', 'Average Ship Ahead Day Count', 'Average Ship Late Day Count','Total Orders Processed'],
'Value': [order_fulfillment_rate, average_ship_ahead_day_count, average_ship_late_day_count, total_orders]
}
metrics_df = pd.DataFrame(metrics)
metrics_df.to_excel('supply_chain_metrics.xlsx', index=False) 
print("Metrics have been saved to 'supply_chain_metrics.xlsx'") 

# Load the dataset from an Excel file
df = pd.read_excel(url)

# Calculate Average Popularity def
average_popularity(series):
    popularity = series.value_counts(normalize=True)return
    popularity.mean()
    
# Calculate Novelty Score def
novelty_score(series):
    unique_items = series.nunique() total_items = len(series)
    return 1 - (unique_items / total_items)
#Calculate merits for recommended items 
average_popularity_score = average_popularity(df['Carrier']) 
novelty_score_value = novelty_score(df['Carrier'])

# Print the calculated metrics
print(f"Average Popularity Score: {average_popularity_score:.4f}") 
print(f"Novelty Score: {novelty_score_value:.4f}")
