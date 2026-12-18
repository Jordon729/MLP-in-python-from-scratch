# Train of thought
17/12/2026
- I need a linear algebra python file that handles all of mathematics behind matrices. 
- Cost function evaluator 
- At some point I need to desisng a way to differentiate all the functions used in the model because we need to use backpropagation. I've vaguely heard of auto differentiation. Need to do research on it. 
- Make the structure of the neural network 
- Make a way to access MNIST dataset. 

18/12/2026
- Plan to make a neuron class and an edge class with each neuron class containing a list of edge objects.
- After thinking about it more, this would be so inefficient and defeats the purpose of making the linear_algebra.py, so the idea now is to create a layer class that has matrices representing weights, activations and nodes.
- create some class that can calculate the activations of the next layer.
- create some auto differentiation file that can allow for back propagation to be used.