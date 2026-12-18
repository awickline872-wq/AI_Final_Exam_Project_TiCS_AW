## DEMONSTRATION AND EXPLANATION
### Question: 
can an Ai recognize Naruto characters.
### How my Ai system works and code explination: 
1) first are bringing in the data path folders with my training and testing data. 
2) then for the train and test folders it sets the image size to make sure they aren't different sizes and the batch size since each image may have a different size and the folders have a different amount of images.
3) then it sets my train and test data sets to trin_X/y and test_x/y using the np.cocatonate function to combine each folder together and the x.numpy to only focus on x and y.numpy to only focus on y. 
4) Then I have a sequential model.
5) #### Layers:
   1) conv2d which looks at a section of the pixels and determines things specific to the image.
   2) batch normalization which normalizes the values to put them on a more similar scale
   3) Activation relu gets rid of the negatives keeps positives
   4) drop out that randomly drops out 50 % of pixels to stop memorization 
   4)  it repeats a buch and has a flatten layer which converts the 2d image to 1d
   5) repeats more than has a dense layer to take the things the AI has learned and make neral connections which also makes the guess
6) then model.summary which outputs the layers and information about the model
7) the model .compile which like starts making ht emodel and making it so it gives you accuracy and loss and choosing the way it optimizes
8) and then model.fit which actually runs and trains the model, and it chooses its epochs.
9) then I set an accuracies variable to the history of accuracy of the history variable 
10) finally I graph that and then show the graph.
### Use of required libraries
    1)
## REFLECTION
* ### What did you try to accomplish, and why did you choose this approach?
* I tried to train an ai to recognize naruto characters

* ### How did you use pandas, NumPy, and matplotlib? Explain one important contribution from each.
* I used Matplotlib to make sure it was geting my images and also to graph the accuracies increase of each epoch, and then I used NumPy to extract the images and labels

* ### What did you adapt or create yourself? How did any tutorials or AI assistance contribute?
* I adapted our cifar10 training model to instead to decider naruto characters rather than animals and vehicles. I did not use any tutorials, but I did use some Ai assistance to help me get my training and testing image folder usable and set up to be in x_train/test and y_train/test format.

* ### What did your baseline comparison and plots reveal? Include at least one numerical result. 
* it shows the accuracy at first going up rapidly but as it gets height it starts slowing down ones it gets to the seventh epoch you watch the accuracy drop a bit and is at .8919 but then goes up again.

* ### What problem or unexpected result did you encounter, and how did you investigate it?
* I didnt have a lot of problems but one problem I had was getting it to graph the accuracy and actually use my images. I wasn't sure about the different format to use to get the ai to use my things so I messed with editing files and thing, but I eventually couldn't figure it out. For the graph it took me a second to figure out how I could get the accuracy data but after messing with stuff and looking at functions I figured out what would give me that data.

* ### What are the limitations of your system? Consider reliability, data quality, bias, privacy, or possible misuse where relevant.
* Some limitations of my system is there's not a lot of data to train off of so it definitely over fits a bunch and the characters aren't the most distinct so there's not a long for it to do since I didn't have enough time to get hundreds od pictured for each character. but I also think I would want to make the AI guess the characters less easily because it really didn't struggle learning them at all.

* ### What would you try next, and why?
* next I would like to maybe expand my data set ot more characters and more images to give the AI more of a challenge. I feel like for this project my data set os really small so with more images and characters it would make it run better and have more diverse learning. 
