import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
'''
seaborn is a python library built on top of matplotlib, it has inbuilt statistical features and templates
seaborn is used primarily in the eda stage
seaborn has inbuilt datasets for practice
-tips(restaurant bills)
-iris(flower classification)
-titanic(survival prediction)
'''

tips = sns.load_dataset('tips')
sns.get_dataset_names() # to view all the preloaded datasets with seaborn
# sns.set_theme(style="whitegrid") # is the default
sns.set_theme(style='darkgrid')
sns.set_palette("pastel")
sns.set_context("paper")
# or
sns.set_theme(
    style="darkgrid",
    palette="pastel",
    context="paper"
)
'''
Figure: The entire plotting area.
Axes: The coordinate system where data is drawn.
Hue: Adds color based on a categorical variable -> compares x among different categories of the hue argument series
Palette: The set of colors used.
Legend: Explains what colors or markers represent.

kde -> kernel density estimation -> smoothed estimation unlike the blocky estimation
KDE (Kernel Density Estimation) is a method for estimating the probability density function (PDF) of a continuous variable.
'''
# sns.histplot(data = tips , x = "total_bill", kde = True , hue = "smoker")
# sns.histplot(
#     data=tips,
#     x="total_bill",
#     bins=20,
#     kde=True,
#     hue="sex",
#     color="skyblue"
# )
# plt.show()

#kdeplot
# sns.kdeplot(
#     data=tips,
#     x="total_bill",
#     fill = True # shades area under the curve
# )

# sns.kdeplot(
#     data=tips,
#     x="total_bill",
#     hue="sex",
#     fill=True
# )

# right skewed-> most of the data on the left
# left skewed -> most of the data on the right

'''
The kde curve depends on the bandwith, which controls how smooth the curve gets
we can adjust it using the bw_adjust = , parameter
smaller bandwidth -> more detailed , more noise
larger bandwidth -> smoother, may hide important patterns

Use KDE when you want to:
 Understand the overall shape of a distribution.
 Compare multiple groups.
 Check for skewness.
 Look for multiple peaks (multimodality).
 Present a cleaner visualization than a histogram.
'''

#Count plot

# sns.countplot(data=tips, x="sex", hue="smoker")
# plt.show()

#bar plot
# sns.barplot(data=tips, x="sex", y="total_bill") # plots the average of the variable
# plt.show()

#day wise spending split by gender
# sns.barplot(data=tips, x="day", y="total_bill", hue="sex")
# plt.show()

'''
What is a boxplot?

A boxplot summarizes data using 5 key numbers:

1. Minimum
2. Q1 (25th percentile)
3. Median (50th percentile)
4. Q3 (75th percentile)
5. Maximum
'''
# sns.boxplot(data=tips, x="day", y="total_bill")
# plt.show()

#scatter plot
# sns.scatterplot(
#     data=tips,
#     x="total_bill",
#     y="tip",
#     hue = "sex",
#     size="size",
#     style = "smoker"
# )
# plt.show()

#lineplot
flights = sns.load_dataset("flights")
# sns.lineplot(data=flights, x="year", y="passengers", hue="month")
# plt.show()

'''
regplot
It plots:
    Scatter plot (actual data points)
    Regression line (best fit line)
    Confidence interval (uncertainty around the line)
'''
# sns.regplot(data=tips, x="total_bill", y="tip")
# plt.show()

#lmplot -> stronger version of regplot
# sns.lmplot(
#     data=tips,
#     x="total_bill",
#     y="tip",
#     hue="sex"
# )
# plt.show()

'''
Heatmap
What is a heatmap?

A heatmap is just:

A table of numbers shown using colors instead of values.

Dark / bright colors = high values
Light colors = low values

Value	Meaning
+1	strong positive relation
0	no relation
-1	strong negative relation
'''
corr = tips.corr(numeric_only=True) # get correlation
# sns.heatmap(corr, annot=True) #plot heatmap
# plt.show()


'''
Pair Plots
    A quick way to see relationships between all numeric features at once
'''
sns.pairplot(tips, hue="sex")
plt.show()

