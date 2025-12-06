nums = (1)

def bimbam():
    if nums % 3 == 0:
        print(nums, "= bim")
    
    else:
        print(nums, "= niether bim nor bam")

    if nums % 5 == 0:
        print(nums, "= bam")
    
    else:
        print(nums, "= niether bim nor bam")
    
while nums < 51:
    bimbam()
    nums += 1