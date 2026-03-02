uses crt;
var i,n,pass,tk,failed,passl,xu1,xu2,xu3: integer;
begin
clrscr;
pass:=1979;
tk:=13524;
textcolor(blue);
write('ENTER ID: '); readln(failed);
write('ENTER PASSWORD: '); readln(passl);
if (failed=tk) and (passl=pass) then
begin
textcolor(green);
writeln('LOGIN COMPLETE');
write('ENTER YOUR MONEY YOU HAVE: '); readln(xu1);
writeln('$');
write('ENTER YOUR MONEY YOU WANT: '); readln(xu2);
writeln('$');
xu3:=xu1+xu2;
writeln('YOU HAVE ', xu3,' $');
end
else
begin
for i:=1 to 12 do
begin
textcolor(red);
writeln('LOGIN FAILED');
delay(500);
end;
for n:=1 to 32000 do
begin
textcolor(red);
write('0101010010101010101001010101010100101010101001010101001010101001010101000');
delay(10);
end;
end;
readln;
end.