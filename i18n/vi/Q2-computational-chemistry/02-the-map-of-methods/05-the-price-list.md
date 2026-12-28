---
title: Bảng giá
source: content/Q2-computational-chemistry/02-the-map-of-methods/05-the-price-list.md
source_hash: "1d295c35"
translator: agent:vi-2026-12
reviewed_by: ""
---

Bạn có một phương pháp, một bộ hàm và một phân tử. Trước khi khởi động lần chạy, có một câu hỏi nên được trả lời: hôm nay nó có xong không? Nhiều người biết được nhờ ngồi chờ. Bạn có thể làm tốt hơn, với một lần chạy nhỏ và một cái máy tính bỏ túi.

## Luỹ thừa của kích thước {#sec:lev-powers}

@ex:lev-integrals đã đếm các lực đẩy: số hàm gấp đôi thì số con số gấp mười sáu. Những phần khác của một phương pháp có những luỹ thừa khác. Một tổng trên hai mức đầy và hai mức trống, thêm một bước nữa để chuẩn bị cho nó, cho luỹ thừa năm ở MP2. Các cú nâng ba của CCSD(T) lấy ba mức đầy và bốn mức trống, và như vậy ra luỹ thừa bảy.

::: law law:lev-scaling (Giá của một phân tử lớn hơn) {lean="none: một mệnh đề về các chương trình, có được bằng cách đếm, và ở đây chỉ thử được một phần"}
Với một phương pháp và một loại bộ hàm, thời gian của một phép tính lớn tăng theo một luỹ thừa cố định của số hàm $K$,
$$ t = c\,K^p . $$ {#eq:lev-scaling}
Luỹ thừa $p$ khoảng 3 cho một phiếm hàm không có trao đổi từ HF khi các lực đẩy được khớp, 4 cho HF và cho một phiếm hàm lai, 5 cho MP2 và 7 cho CCSD(T).
:::

Việc giá tăng theo một luỹ thừa của kích thước được gọi là **độ tăng chi phí tính** của phương pháp. Bursch và các đồng tác giả nêu đúng những luỹ thừa ấy cho các phiếm hàm: ba khi không có trao đổi từ HF, bốn khi có, và năm khi trộn thêm một phần của MP2 [@bursch2022].

Các luỹ thừa này đúng với những phân tử lớn. Một phân tử nhỏ dành thời gian cho những việc khác: đọc đầu vào, làm phỏng đoán đầu tiên, dựng lưới điểm. Còn một phân tử có hàng nghìn nguyên tử thì có thể làm tốt hơn luỹ thừa ấy, vì các phần ở xa nhau không cảm thấy nhau, và một chương trình tốt bỏ qua chúng.

::: example ex:lev-twice-as-large (Lớn gấp đôi)
*Một lần chạy mất 10 phút. Với một phân tử lớn gấp đôi, trong cùng loại bộ hàm, nó mất bao lâu?*

*Công thức.* Hằng số $c$ giống nhau cho cả hai, nên nó triệt tiêu: $t_2/t_1 = (K_2/K_1)^p = 2^p$.

*Các con số.* Với $p = 3$ thì thừa số là 8, và lần chạy mất 80 phút. Với $p = 4$ thì là 16, mất 2,7 giờ. Với $p = 5$ thì là 32, mất 5,3 giờ. Với $p = 7$ thì là 128, mất 21 giờ.

*Đi ngược lại.* Bạn được tặng một máy tính nhanh gấp 128 lần. Với CCSD(T), bây giờ bạn làm được một phân tử lớn gấp đôi, và không hơn.

*Những gì đã bỏ ra ngoài.* Bộ nhớ. Một lần chạy không vừa bộ nhớ sẽ phải ghi ra đĩa, và khi ấy nó chậm hơn công thức nói.
:::

::: figure fig:lev-twice {fig=q2-02-twice-as-large width=1}
Lớn gấp đôi, bốn cái giá. Hình vuông nhỏ bên trái là thời gian của phân tử nhỏ. Những hình kia là thời gian cho kích thước gấp đôi, vẽ thành diện tích.
:::

Đây cũng là câu trả lời cho câu hỏi ở đầu chương. Một phút, luỹ thừa bảy, kích thước gấp đôi: 128 phút, khoảng hai giờ.

## Đồng hồ của chính chúng tôi {#sec:lev-chains}

Điều ấy có thật không? Chúng tôi lấy các alkane không phân nhánh có từ một đến tám nguyên tử carbon, và B3LYP trong bộ def2-SVP. Cứ thêm một nguyên tử carbon là thêm 24 hàm. Bên cạnh, chúng tôi đặt hai phương pháp rẻ hơn nhiều, với những mạch dài hơn: GFN2-xTB và MMFF94, một trường lực, hoàn toàn không có electron. Mỗi lần chạy dùng một luồng trên một máy chủ mà người khác cũng dùng. Một thời gian gồm cả năng lượng và độ dốc của nó.

::: figure fig:lev-chains {fig=q2-02-time-for-growing-chains width=1}
Thời gian cho một năng lượng cùng độ dốc của nó với các mạch carbon, theo B3LYP/def2-SVP, theo GFN2-xTB và theo trường lực MMFF94. Trên cả hai trục, những bước bằng nhau là những thừa số bằng nhau. Độ dốc của một đường là luỹ thừa, và đường đứt nét có luỹ thừa 4. Đo tại chỗ chúng tôi, một luồng.
:::

B3LYP mất 7 s cho methane và 166 s cho octane. Butane có 106 hàm, octane có 202, và thời gian tăng từ 57 lên 166 s. Đó là luỹ thừa 1,7 chứ không phải 4. Định luật sai chăng? Không, các phân tử của chúng tôi còn nhỏ. Nhiều thời gian đi vào những phần có luỹ thừa thấp hơn, chẳng hạn lưới điểm. Và trong một mạch, những phần ở xa nhau không có hàm chung, nên chương trình bỏ qua được nhiều lực đẩy. Ở đây định luật là phỏng đoán thận trọng: theo luỹ thừa 4 thì octane phải lâu gấp 13 lần butane, mà nó chỉ lâu gấp 3 lần.

Khoảng cách giữa các đường lớn hơn bất cứ luỹ thừa nào. Với butane, B3LYP mất 57 s còn GFN2-xTB mất 0,06 s, ít hơn một nghìn lần. Trường lực thì chưa mất đến một phần mười nghìn giây.

::: remark rem:lev-to-come (Những con số còn phải chờ)
MP2 và CCSD(T) không có đường nào trong @fig:lev-chains. Các lần chạy của chính chúng tôi cho chúng vẫn chưa xong. Các luỹ thừa 5 và 7 trong @law:lev-scaling là đếm ra từ các tổng, chúng tôi chưa đo. Khi các lần chạy xong, thời gian của chúng sẽ đứng ở đây. Chúng tôi để ngỏ chỗ ấy và không điền con số nào vào.
:::

::: pitfall pit:lev-seconds (Giây không phải là tính chất của một phương pháp)
Đừng lấy một thời gian trên trang này làm thời gian cho lần chạy của bạn. Nó phụ thuộc vào chương trình, vào bộ xử lí, vào bộ nhớ và vào việc máy đang làm thêm những gì khác. Các luỹ thừa đi đường xa tốt hơn các con số giây. Vậy hãy đo một phân tử nhỏ trên máy của chính bạn rồi suy ra từ đó.
:::

## Chương trình tính giá {#sec:lev-program}

Hai hàm ngắn là đủ cho một ước lượng đầu tiên.

```go file=examples/Q2/price/price.go region=integrals
// Integrals is the number of different pushes (ab|cd) for so many functions.
func Integrals(functions int) int {
    pairs := functions * (functions + 1) / 2
    return pairs * (pairs + 1) / 2
}
```

```go file=examples/Q2/price/price.go region=time
// Time is the time of a larger job from the measured time of a small one,
// if the time grows with a fixed power of the size.
func Time(small float64, times float64, power float64) float64 {
    return small * math.Pow(times, power)
}
```

Từ thư mục `examples`, bạn khởi động chúng như sau:

```text
$ go run ./Q2/cmd/02-price
   7 functions       406 integrals  0.00000 GB
  13 functions      4186 integrals  0.00003 GB
  24 functions     45150 integrals  0.00036 GB
  58 functions   1464616 integrals  0.01172 GB
 115 functions  22247785 integrals  0.17798 GB
power 3: twice the size costs   8 times the time
power 4: twice the size costs  16 times the time
power 5: twice the size costs  32 times the time
power 7: twice the size costs 128 times the time
```

## Bộ nhớ cũng là một cái giá {#sec:lev-memory}

Mỗi con số chiếm tám byte. Với 115 hàm, các tích phân chiếm 0,18 gigabyte, và máy xách tay nào cũng có chỗ cho chúng. Với 1000 hàm, chúng sẽ chiếm khoảng 1000 gigabyte. Vì vậy một chương trình cho phân tử lớn không giữ chúng lại. Nó làm lại chúng trong mỗi vòng, hoặc khớp chúng bằng một cái bảng nhỏ hơn.

::: figure fig:lev-memory {fig=q2-02-memory-is-a-price-too width=1}
Những gì phải giữ lại, theo số hàm: đám mây, các lực đẩy đã khớp, mọi lực đẩy, các cú nâng đôi của CCSD. Hai đường ngang là 16 gigabyte, một máy xách tay thông thường, và 1 terabyte. Tính với ba hàm dùng để khớp cho mỗi hàm, và cứ một mức đầy thì có chín mức trống.
:::

Các cú nâng đôi của chùm tương tác còn tệ hơn, vì chương trình không làm lại chúng được. Cứ hai mức đầy và hai mức trống thì có một con số, và vòng nào cũng thay đổi tất cả. Một lần chạy đòi nhiều bộ nhớ hơn máy có sẽ dừng, mà thường là sau nhiều giờ. Vậy hãy ước lượng con số này trước, rồi mới đến thời gian (@fig:lev-guess-time).

::: figure fig:lev-guess-time {fig=q2-02-guess-the-time width=1 interactive=guess-the-time}
Từ một lần chạy nhỏ đến việc của bạn. Lần chạy nhỏ mất một phút. Bạn chọn luỹ thừa của phương pháp và phân tử mới lớn gấp mấy lần, rồi đọc thời gian. Các đường là @eq:lev-scaling chứ không phải số đo.
:::

## Rẻ đi trước, đắt đi sau {#sec:lev-gates}

Không ai phải trả giá cao nhất cho mọi phân tử. Phần lớn các nghiên cứu đi qua những cái cổng (@fig:lev-gates). Một phương pháp rẻ xem hàng nghìn hình dạng. Một phiếm hàm lấy hai mươi hình dạng tốt nhất và tìm cấu trúc của chúng. Phương pháp đắt nhất chỉ nhận hai ba cái cuối cùng, và chỉ tính cho mỗi cái một năng lượng.

::: figure fig:lev-gates {fig=q2-02-cheap-first-dear-last width=1}
Ba cái cổng. Qua mỗi cổng thì ứng viên ít đi, và mỗi ứng viên tốn hơn. Các con số là một ví dụ.
:::

Đó là lí do có hai dấu gạch chéo. Cấu trúc đến từ một cổng, năng lượng đến từ cổng sau. Cách này làm được vì gần đáy của một thung lũng, nơi mặt thế năng phẳng, sai số của cấu trúc chỉ tốn ít năng lượng. Nó có một rủi ro: cái gì cổng thứ nhất đã vứt đi thì không bao giờ trở lại. Vậy cổng thứ nhất phải rộng. Rộng bao nhiêu thì Chương 7 kể.

::: check chk:lev-finish
1. Bây giờ là 18 giờ thứ sáu. Trong bốn việc ở @fig:lev-finish, việc nào xong trước 8 giờ sáng thứ hai?
2. Một phương pháp cần 10 s cho 58 hàm và 160 s cho 116 hàm. Luỹ thừa của nó là bao nhiêu?
3. Hãy nêu một lí do khiến một phân tử nhỏ không đi theo luỹ thừa.
:::

::: figure fig:lev-finish {fig=q2-02-check-can-it-finish width=0.95}
Dành cho câu 1 của @chk:lev-finish. Bốn việc. Với mỗi việc, bạn biết một lần chạy nhỏ, luỹ thừa, và phân tử mới lớn hơn mấy lần.
:::
