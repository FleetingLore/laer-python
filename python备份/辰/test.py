import dv

test_grating = dv.new_grating(4)
print("\033[90m这是一个二进制三维格的映像：")
for z in range(4):
    for y in range(4):
        for x in range(4):
            print(f"[x={x}][y={y}][z={z}]{test_grating[z][y][x]}")














print("\033[90m这是一个方块空间的映像：")
for i in dv.new_block(2): print(i)
print("\033[90m这是一个画布的二维生成序列：")
for j in dv.new_graph(3): print(j)