println(VERSION)
for i in 0:200
    error_pct = (200-i)/200*100
    values = (i,round(Int,i*100/200),round(Int,i/200*100),100-round(Int,error_pct),
              round(Int,100-error_pct),div(i+1,2),div(i,2),div(i,2)+Int(i%4==3))
    println(join(values, ","))
end
