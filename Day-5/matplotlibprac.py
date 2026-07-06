import matplotlib.pyplot as plt
'''
matplotlib -> converts numerical data into visualizations
'''
#basic workflow
x = [1, 2, 3, 4]
y = [2, 4, 6, 8]

'''
#line plot
# plt.plot(x, y) # this step creates the plot

# customizing line style
# plt.plot(x,y,color="red", linestyle = "-.",marker = "s")

# for multiple lines
x = [1, 2, 3, 4, 5]

y1 = [1, 2, 3, 4, 5]
y2 = [1, 4, 9, 16, 25]

plt.plot(x,y1,label="Linear")
plt.plot(x,y2,label="Quadratic")
plt.title("Training Loss curve")
plt.xlabel("Epochs")
plt.ylabel("Loss")

plt.legend() # adds the legend box, to the plot, most important when we are having multiple lines
plt.show() # this step shows the plot

'''

#Scatter Plot
# plt.scatter(x,y , color = "red" , s = 100 , alpha= 0.6) # shows only points without connecting them
# s stands for size of the point, alpha tells the transparency of the marked point which is used to find overlapping points
# plt.show()

x = [1, 2, 3, 4, 5]
y = [2, 4, 1, 8, 7]
classes = [0, 1, 0, 1, 1]

# when using classes, we can map different classes with different colors, coloring is taken care by cmap
# plt.scatter(x, y, c=classes, cmap='viridis') 
# plt.colorbar() # kind of a legend which helps us tell a point belongs to which class
# plt.show()

# x = [1, 2, 3, 4, 5, 6]
# y = [2, 4, 1, 8, 7, 5]
# labels = [0, 1, 0, 1, 2, 2]

# plt.scatter(x, y, c=labels, cmap='rainbow', s=100)

# plt.colorbar()
# plt.show()


#Bar charts
categories = ['A', 'B', 'C', 'D']
values = [10, 24, 18, 30]

# plt.bar(categories, values , color = "skyblue" , edgecolor= 'Black') # for vertical bars
# plt.hbar(categories,values) # for horizontal bars

# plt.show()

# Histogram -> continuous, no gaps between bars
data = [1, 2, 2, 3, 3, 3, 4, 5, 5, 6]
data1 = [1, 3,3, 3, 3, 3, 4, 5, 5, 6]

# plt.figure(figsize=(8,4)) #used to set the size for the plots
# plt.hist(data , bins = 6 , color = 'yellow' , edgecolor ="black" , alpha = 0.5) # bins tells the number of ranges to divide the data in
# plt.hist(data1, bins = 6, color = 'red' , edgecolor = 'black' , alpha=0.5)
# plt.grid(True) # adds a grid pattern in the plot
# plt.show()

#SUBPLOTS -> helps us plot multiple plots in one figure
# basic syntax: plt.subplot(rows, cols, index)

# plt.subplot(1, 2, 1)
# plt.plot([1,2,3],[2,4,6])
# plt.title("Plot 1")

# plt.subplot(1, 2, 2)
# plt.plot([1,2,3],[1,4,9])
# plt.title("Plot 2")

# plt.show()



#alt way
#fig stores the entire canvas, whereas axes let's us alternate the specific plots in the canvas
# fig, axes = plt.subplots(1, 2, figsize=(10,4))

# axes[0].plot([1,2,3],[2,4,6])
# axes[0].set_title("Linear")

# axes[1].plot([1,2,3],[1,4,9])
# axes[1].set_title("Quadratic")

# plt.show()

# alt way, for multiple rows and columns
fig, axes = plt.subplots(2, 2, figsize=(8,8))

axes[0,0].plot([1,2,3],[2,4,6])
axes[0,0].set_title("A")

axes[0,1].plot([1,2,3],[1,4,9])
axes[0,1].set_title("B")

axes[1,0].plot([1,2,3],[3,6,9])
axes[1,0].set_title("C")

axes[1,1].plot([1,2,3],[2,3,5])
axes[1,1].set_title("D")

plt.tight_layout()
plt.show()