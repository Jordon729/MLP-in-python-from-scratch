import linear_algebra as linalg  

class Layer(): # stores the weights, biases and activations of neurons in each layer
    def __init__(self, numNeurons, numNextLayerNeurons):
        self.weights = linalg.Matrix(numNeurons, numNextLayerNeurons) # 2D array of weights linking the current layer and next layer
        self.activations = linalg.Matrix(numNeurons, 1)
        self.biases = linalg.Matrix(numNeurons, 1)

    def changeWeight(self, neuronIndex: int,  gradient: linalg.Matrix, learningFactor: float) -> None: 
            # changes weights for a given neuron
            # takes in the index of the neuron, gradient matrix, learning factor and alters the weights for that neuron using w = w - lf * gradient
            change = linalg.MatOp.scale(gradient, learningFactor)
            for weightIndex in range(len(self.weights.arr[neuronIndex])):
                 self.weight.alter((neuronIndex,weightIndex), self.weights.arr[neuronIndex][weightIndex] - change[weightIndex][0])
    def changeBias(self, neuronIndex: int, value: float):
         self.biases.alter((neuronIndex, 0), value)


class InputLayer(Layer):
    def __init__(self, numNeurons, numNextLayerNeurons):
          super().__init__(numNeurons, numNextLayerNeurons)

    def setActivations(self):
         pass # reads the mnist image and converts into a vector that is used to make the neurons

    
class LayerOperations():
     @staticmethod
     def calculateActivations(lastlayer: Layer, currentlayer: Layer) -> None:
          # calculates activations for the current layer based on the last layer
          pass 

     