
# 计算定投的复利收益

def compound_interest_count():
    
    term = int(input("请输入你要投入的周期："))
    money = int(input("请输入你每期要投入的钱："))
    rate = float(input("请输入每期的利率，用0-1的小数表示："))
        
        
    total_asset = 0

    # _ 是一个约定俗成的变量名，表示我们不关心循环中这个变量的具体值，
    # 只是需要它来控制循环次数而已。
    for _ in range(term):
        total_asset += money #步骤1：现在的钱=现在的钱+新投的钱
        total_asset *= (1 + rate) # 步骤2：现在的钱=现在的钱x（1+收益率）
    result_rate = total_asset/(money*term)-1
    print(total_asset)
    print(f"收益率为{result_rate*100}%!")

compound_interest_count()