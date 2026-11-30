文件目录结构：
./bpjm-test.py	查询大批量域名，可以调整timeout，lifetime，并发数
./dns_retry.py	针对未查询到结果的域名，进行二次查询，可以调整timeout，lifetime，并发数
./dns.txt			需要查询的域名，每行一条域名
./result.txt		域名查询结果，结果显示在每条域名同一行之后

使用方法：
直接运行python bpjm-test.py


