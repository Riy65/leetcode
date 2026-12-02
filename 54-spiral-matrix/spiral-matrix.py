class Solution(object):
    def spiralOrder(self, matrix):
        
        total=len(matrix) * len(matrix[0])
        count=0
        start_row=0
        end_col=len(matrix[0]) - 1
        end_row=len(matrix) - 1
        start_col=0
        result=[]
        while count<total:
            for a in range(start_col,end_col+1):
                result.append(matrix[start_row][a])
                count+=1
            start_row+=1
            for b in range(start_row,end_row+1):
                result.append(matrix[b][end_col])
                count+=1
            end_col-=1
            if start_row <= end_row:
                for c in range(end_col,start_col-1,-1):
                    result.append(matrix[end_row][c])
                    count+=1
                end_row-=1
            if start_col <= end_col:
                for d in range(end_row,start_row-1,-1):
                    result.append(matrix[d][start_col])
                    count+=1
            start_col+=1
        return result
       
        