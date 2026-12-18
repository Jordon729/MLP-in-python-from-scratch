class Matrix(): 
    def __init__(self, numRows: int, numColumns: int) -> None: # for vectors im going to use this class as well just with columns set to 1
        self.numRows = numRows
        self.numColumns = numColumns
        self.arr = []
        for i in range(numRows):
            l = []
            for j in range(numColumns):
                l.append(None)
            self.arr.append(l)

    def alter(self, index: tuple[int, int], value ) -> None: 
        self.arr[index[0]][index[1]] = value    

    def transpose(self) -> Matrix:
        ans = Matrix(self.numRows, self.numColumns)
        for rowindex in range(len(self.arr)):
            row = self.arr[rowindex]
            for itemindex in range(len(row)):
                item = row[itemindex]
                ans.alter((itemindex, rowindex), item)

        return ans



class MatOp():
    @staticmethod
    def mult( m1: Matrix, m2: Matrix) -> Matrix:
        # to find the matrix mult of self.arr * m, we can transpose m and then iterate through
        # m^T row by row to find the first rows values, then increment the index of self.arr and repeat
        transposed = m2.transpose()
        ans = Matrix(m1.numRows, m2.numColumns)
        for srowind in range(len(m1.arr)):
            for prowind in range (len(transposed.arr)):
                sum = 0
                for i in range(len(m1.arr[srowind])):
                    sum += m1.arr[srowind][i] * transposed.arr[prowind][i]
                ans.alter((srowind, prowind), sum)

        return ans

    def scale(m: Matrix, n: int) -> Matrix:
        ans = Matrix(m.numRows, m.numColumns)
        for rowind in range(m.numRows):
            for colind in range(len(m.arr[rowind])):
                ans.alter((rowind, colind), m.arr[rowind][colind] * ans)
    
    @staticmethod
    def add(m1: Matrix, m2: Matrix) -> Matrix:
        ans = Matrix(m1.numRows, m1.numColumns)
        for rowind in range(len(m1.arr)):
            for colind in range(len(m1.arr[rowind])):
                ans.alter((rowind,colind), m1.arr[rowind][colind] + m2.arr[rowind][colind])
        return ans
    
    @staticmethod
    def cost(predicted: Matrix, actual: Matrix) -> int: # vectors
        cost = 0 
        for i in range(predicted.arr):
            cost += (predicted.arr[i][0] - actual.arr[i][0]) ** 2
        return int

    @staticmethod
    def relu(m: Matrix) -> Matrix:
        ans = Matrix(m.numRows, m.numColumns)
        for r in range (m.numRows):
            for itemind in range(m.numColumns):
                term = m.arr[r][itemind]
                if term < 0:
                    term = 0
                ans.alter((r, itemind), term)

        return ans
    

