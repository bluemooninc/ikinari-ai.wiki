# i2c通信でHello World

Raspberry Pi に SSHで入って LCD の接続チェックを行う。

```
>ssh pi@192.168.33.10
password: raspberry
>cd
>sudo i2cdetect -y 1
>cd ikinari-ai
>python lcd.py Hello-World!
```

