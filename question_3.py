hourly_consumption=2.5
cost_by_liter=1800
run_time=5
total_fuel_consumed=hourly_consumption*run_time
total_fuel_cost=total_fuel_consumed*cost_by_liter
print('the generator will consume ' + str(total_fuel_consumed)+ ' liters and it will cost ' +str(total_fuel_cost)+' rwf')