import plotly.graph_objs as go 
import plotly.io as pio
import plotly.express as px
import pandas as pd

# Visualization     
import matplotlib.pyplot as plt


# Initializing Plotly
pio.renderers.default = 'colab'



# Import and preview Dataset 1
dataset1 = pd.read_csv("Data/covid.csv")
dataset1.head()



# summary of Dataset 1
dataset1.info()



# Import and preview Dataset 2
dataset2 = pd.read_csv('Data/covid_grouped.csv')
dataset2.head()



# Summary of Dataset 2
dataset2.info()



# Drop NewCases, NewDeaths, NewRecovered columns from dataset1
dataset1.drop(['NewCases', 'NewDeaths', 'NewRecovered'], axis=1, inplace=True)
dataset1.sample(5)

# import kaleido 
import kaleido as kd

# Reuse a single Kaleido browser instance across .write_image() cells to avoid render timeouts
kd.start_sync_server()

# Dataset1 as a table
from plotly.figure_factory import create_table

colorscale = [[0,"#606E72"], [.5,"#AFCCCF"], [1, '#EEEEEE']]

table_fig = table = create_table(dataset1.head(15), colorscale=colorscale)

table.show()

table_fig.write_image("Images/Table_DS1.png", scale=2)



# Bar Representation of Total Cases
fig1 = px.bar(dataset1.head(15), x='Country/Region', y='TotalCases', height=485, color='TotalCases', hover_data=['Country/Region', 'Continent'])
fig1.show()
fig1.write_image("Images/Bar_Chart_TotalCases.png", scale=2)



# Bar Representation of Total Deaths
fig2 = px.bar(dataset1.head(15), x='Country/Region', y='TotalDeaths', height=485, color='TotalDeaths', hover_data=['TotalCases', 'Continent'])
fig2.show()
fig2.write_image("Images/Bar_Chart_TotalDeaths.png", scale=2)



# Bar Representation of Total Tests (Horizontal Orientation)
fig3 = px.bar(dataset1.head(15), x='TotalTests', y='Country/Region', color='TotalTests', orientation='h', height=525, hover_data=['TotalCases', 'TotalDeaths', 'Continent'])
fig3.show()
fig3.write_image("Images/Bar_Chart_TotalTests_Hor.png", scale=2)



# Bar Representation of Total Tests per continent
fig4 = px.bar(dataset1.head(15), x='TotalTests', y='Continent', orientation='h', color='TotalTests', height=480, hover_data=['Country/Region', 'TotalCases', 'TotalDeaths'])
fig4.show()
fig4.write_image("Images/Bar_Chart_TotalTests_Continent.png", scale=2)



# Scatter Plot of Total Cases by Continent
fig5 = px.scatter(dataset1, x='Continent', y='TotalCases', color='TotalCases', size="TotalCases", size_max=80, hover_data=['Country/Region'])
fig5.show()
fig5.write_image("Images/Scatter_TotalCases_Continent.png", scale=2)



# Scatter Plot of Total Cases by Continent, with Logarithmic Y-Axis
fig6 = px.scatter(dataset1.head(50), x='Continent', y='TotalCases', color='TotalCases', size="TotalCases", hover_data=['Country/Region'], size_max=80, log_y=True)
fig6.show()
fig6.write_image("Images/Scatter_TotalCases_Log-Y.png", scale=2)



# Scatter Plot of Total Tests by Continent, with Logarithmic Y-Axis
fig7 = px.scatter(dataset1.head(50), x='Continent', y='TotalTests', color='TotalTests', size='TotalTests', hover_data=['Country/Region', 'TotalCases'], size_max=80, log_y=True)
fig7.show()
fig7.write_image("Images/Scatter_TotalTests_Continent_Log-Y.png", scale=2)



# Scatter Plot chart of Total Cases by Country/Region
fig8 = px.scatter(dataset1.head(100), x='Country/Region', y='TotalCases', color='TotalCases', size='TotalCases', size_max=60, hover_data=['TotalTests', 'TotalDeaths'])
fig8.show()
fig8.write_image("Images/Scatter_TotalCases_Country.png", scale=2)



# Total Cases with vairious colors as countries, & Logarithmic Y-Axis
fig9 = px.scatter(dataset1.head(30), x='Country/Region', y='TotalCases', color='Country/Region', size='TotalCases', size_max=60, hover_data=['Continent', 'TotalTests', 'TotalDeaths'], log_y=True)
fig9.show()
fig9.write_image("Images/Scatter_TotalCase_Log-Y(2).png", scale=2)



# Total Deaths in Top 10 Countries/Region and Countries shown as various colors
fig10 = px.scatter(dataset1.head(10), x='Country/Region', y='TotalDeaths', color='Country/Region', size='TotalDeaths', size_max=80, hover_data=['Continent', 'TotalCases', 'TotalTests'])
fig10.show()
fig10.write_image("Images/Scatter_TotalDeaths_10Countries.png", scale=2)



# Tests Per Million 
fig11 = px.scatter(dataset1.head(30), x='Country/Region', y='Tests/1M pop', color='Country/Region', size='Tests/1M pop', size_max=60, hover_data=['Continent', 'TotalCases', 'Tests/1M pop']) 
fig11.show()
fig11.write_image("Images/Scatter_TotalPerMillion.png", scale=2)



# Total Deaths out of Total Cases
fig12 = px.scatter(dataset1.head(30), x='TotalCases', y='TotalDeaths', size='TotalDeaths', size_max=80, color='TotalDeaths', hover_data=['Country/Region', 'Continent'])
fig12.show()
fig12.write_image("Images/Scatter_TotalDeaths_XTotalCases.png", scale=2)



# Total Deaths out of Total Cases with logarithmic Y and X axis
fig13 = px.scatter(dataset1.head(30), x='TotalCases', y='TotalDeaths', size='TotalDeaths', size_max=80, color='TotalDeaths', hover_data=['Country/Region', 'Continent'], log_x=True, log_y=True)
fig13.show()
fig13.write_image("Images/Scatter_TotalDeaths_XTotalCases_LOGXY.png", scale=2)



# Bar Chart of confirmed cases chronologically
fig14 = px.bar(dataset2, x='Date', y='Confirmed', color='Confirmed', hover_data=['Date', 'Confirmed', 'Country/Region'], height=450)
fig14.show()
fig14.write_image("Images/Bar_Chart_Confirmed.png", scale=2)



# Bar chart for Confirmed Cases with Logarithmic Y axis
fig15 = px.bar(dataset2, x='Date', y='Confirmed', color='Confirmed', hover_data=['Date', 'Confirmed','Country/Region'], log_y=True, height=450)
fig15.show()
fig15.write_image("Images/Bar_Chart_Confirmed_Log-Y.png", scale=2)



# Bar Chart for Total Deaths Chronologically
fig16 = px.bar(dataset2, x='Date', y='Deaths', color='Deaths', hover_data=['Date', 'Confirmed', 'Country/Region'], height=450)
fig16.show()
fig16.write_image("Images/Bar_Chart_Deaths.png", scale=2)



# getting all rows with Country "US"
df_US = dataset2.loc[dataset2["Country/Region"]=="US"]

# Bar Chart of Confirmed Cases in US  
fig17 =px.bar(df_US, x='Date', y='Confirmed', labels={'Confirmed': 'Confirmed Cases(USA)'}, color='Confirmed', height=450)
fig17.show()
fig17.write_image("Images/Bar_Chart_Confirmed_US.png", scale=2)



# Bar Chart of Recovered Cases by Date in the US
fig18 = px.bar(df_US, x='Date', y='Recovered', labels={'Recovered': 'Recovered Cases(USA)'}, height=450)
fig18.show()
fig18.write_image("Images/Bar_Chart_Recovered_US.png", scale=2)



# Line Chart showing No. of Deaths in the US
fig19 = px.line(df_US, x='Date', y='Deaths', labels={'Deaths': 'No. of Deaths(USA)'}, height=450)
fig19.show()
fig19.write_image("Images/Line_Chart_Deaths_US.png", scale=2)



# Visualize the "Confirmed" Cases data as Maps
fig20 = px.choropleth(dataset2,
              locations="iso_alpha",
              color="Confirmed",
              hover_name="Country/Region", 
              color_continuous_scale="Blues",
              animation_frame="Date")

fig20.show()
fig20.write_image("Images/Choropleth_Map_Confirmed.png", scale=2)



# Visualize the "Deaths" Cases data as Maps
fig21 = px.choropleth(dataset2,
              locations="iso_alpha",
              color="Deaths",
              hover_name="Country/Region", 
              color_continuous_scale="Viridis",
              animation_frame="Date")
fig21.show()
fig21.write_image("Images/Choropleth_Map_Deaths.png", scale=2)



# Bar Chart showing values for different dates using a slider
fig22 = px.bar(dataset2, x="WHO Region", y="Confirmed", labels={'Confirmed': 'No. of Confirmed Cases'}, color="WHO Region", 
       animation_frame="Date", hover_name="Country/Region")
fig22.show()
fig22.write_image("Images/Bar_Chart_WHORegion_Confirmed.png", scale=2)

# Shut down the Kaleido browser server once all chart images are saved
kd.stop_sync_server()


# Importing dataset3
dataset3 = pd.read_csv('Data/coviddeath.csv')
dataset3.head()



# Group Data in the Condition column
dataset3.groupby(['Condition']).count()



# Import wordcloud
from wordcloud import WordCloud

# Creating a list of all the Conditions
sentences = dataset3['Condition'].tolist()

# convert the list into a single string
sentences_as_string = ' '.join(sentences)

# creating wordcloud of all the strings
plt.figure(figsize=(20, 20))
plt.imshow(WordCloud().generate(sentences_as_string))

plt.savefig("Images/WordCloud1.png", dpi=350)
plt.show()



# creating a list of all the Condition Groups
condition_group_sentences = dataset3['Condition Group'].tolist()

# convert the list into a single string
cg_as_string = ' '.join(condition_group_sentences)

# creating wordcloud of all the strings
plt.figure(figsize=(20, 20))
plt.imshow(WordCloud().generate(cg_as_string))

plt.savefig("Images/WordCloud2.png", dpi=350)
plt.show()

