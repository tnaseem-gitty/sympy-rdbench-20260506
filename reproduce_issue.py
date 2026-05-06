from sympy import *

def test_block_matrix():
    a = MatrixSymbol("a", 2, 2)
    z = ZeroMatrix(2, 2)
    print("a:", a)
    print("z:", z)
    
    blocks = [[a, z], [z, z]]
    print("blocks:", blocks)
    
    b = BlockMatrix(blocks)
    print("b:", b)
    print("b.blocks:", b.blocks)
    print("b.shape:", b.shape)
    print("b.blockshape:", b.blockshape)

    print("\nTesting b * b:")
    try:
        result1 = b * b
        print("b * b:", result1)
        result1_collapsed = block_collapse(result1)
        print("block_collapse(b * b):", result1_collapsed)
    except Exception as e:
        print(f"Exception occurred: {type(e).__name__}: {str(e)}")

    print("\nTesting b._blockmul(b):")
    try:
        result2 = b._blockmul(b)
        print(result2)
    except Exception as e:
        print(f"Exception occurred: {type(e).__name__}: {str(e)}")

    print("\nTesting b * b * b:")
    try:
        result3 = b * b * b
        print("b * b * b:", result3)
        result3_collapsed = block_collapse(result3)
        print("block_collapse(b * b * b):", result3_collapsed)
    except Exception as e:
        print(f"Exception occurred: {type(e).__name__}: {str(e)}")

    print("\nChecking type of b._blockmul(b).blocks[0, 1]:")
    try:
        print(type(b._blockmul(b).blocks[0, 1]))
    except Exception as e:
        print(f"Exception occurred: {type(e).__name__}: {str(e)}")

if __name__ == "__main__":
    test_block_matrix()
    print("\nScript completed successfully.")
