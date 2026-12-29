cat(as.character(getRversion()), "\n", sep="")
for (i in 0:200) {
    error_pct <- (200-i)/200*100
    y <- c(i,round(i*100/200),round(i/200*100),100-round(error_pct),
           round(100-error_pct),(i+1L) %/% 2L,i %/% 2L,
           i %/% 2L + as.integer(i %% 4L == 3L))
    stopifnot(all(y==as.integer(y)))
    cat(paste(as.integer(y),collapse=","),"\n",sep="")
}
