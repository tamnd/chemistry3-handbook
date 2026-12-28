---
title: Gắn lại các nhãn
source: content/Q2-computational-chemistry/10-spectra-from-a-file/03-put-the-labels-back.md
source_hash: "c54f5635"
translator: agent:vi-2026-12
reviewed_by: ""
---

Ta đã có cách biến một tệp thành một dự báo. Giờ đến hai cái chai. Với máy tính, hai ứng viên trông thế nào? @fig:irn-candidates cho thấy chúng.

## Hai ứng viên, ba hình dạng {#sec:irn-candidates}

::: figure fig:irn-candidates {fig=q2-10-ethanol-or-ether width=1}
Dimethyl ether và hai hình dạng của ethanol ở các điểm thấp nhất của năng lượng, do người khác tính [@cccbdbwaves2022]. Dimethyl ether và ethanol dạng anti: B3LYP/6-31G*. Ethanol dạng gauche: HF/6-31G*.
:::

Có ba mô hình chứ không phải hai. Dimethyl ether chỉ có một hình dạng khi đứng yên. Nhưng nhóm OH của ethanol quay được, và nó nghỉ ở ba góc. Ở dạng *anti*, nguyên tử hydrogen gắn với oxygen chỉ ra xa nhóm CH₃. Ở hai dạng *gauche*, nó quay sang bên này hoặc bên kia, và hai dạng này là ảnh trong gương của nhau. Năng lượng của chúng rất gần nhau: gauche cao hơn anti 0,4 kJ/mol với HF/6-31G*, 0,3 với MP2/cc-pVTZ và 0,7 với B2PLYP/aug-cc-pVTZ [@cccbdbenergy2022]. (B2PLYP là một phiếm hàm lấy một phần năng lượng của nó từ MP2.) Khoảng ấy nhỏ hơn mức mà các phương pháp này có thể sai. Vì vậy ta phải tính đến cả ba. Dạng nào trong ba dạng đông lại trong một màng ở gần 10 K? Phép tính cho một phân tử đơn lẻ không nói được, nên ta so với từng dạng một.

Trước khi nhìn bất cứ đường cong nào, hãy dự báo từ cấu trúc. Chỉ ethanol có liên kết O-H. Dải của nó phải đứng ở trên cao, nơi dimethyl ether chẳng có gì. Chỉ cần thế thôi sao?

Với một nhà hoá học thì đủ rồi, và một cuốn sách về phổ cũng nói vậy (@sec:ifr-crowd). Nhưng câu hỏi của chúng ta là câu khác: một *phép tính* đi được bao xa? Và ở đây dải O-H lại là nhân chứng tệ nhất. Một phân tử ethanol đứng riêng có một vạch O-H nhọn. Người ta đo được nó ở 3653 cm⁻¹, với những phân tử đơn lẻ bị giữ trong một chất khí đông lạnh thành rắn [@cccbdbethanol2022]. Cái gò của chai B có đỉnh gần 3300 và rộng 300. Nếu không biết về liên kết hydrogen thì bạn sẽ gọi đây là một thất bại.

Vậy hãy tạm gác phần trên 2700 cm⁻¹ sang một bên, và xem phần còn lại có phân xử được không.

## Chương trình hoàn hảo {#sec:irn-two-on-two}

Một chương trình hoàn hảo sẽ cho gì với hai phân tử này? Nó cho các dải của phân tử đứng một mình, không có hàng xóm. Các dải ấy đã được đo, nên ta tự đóng vai chương trình hoàn hảo được. Trong bảng là tất cả các dải ấy giữa 800 và 1300 cm⁻¹.

| phân tử | các dải, cm⁻¹ |
| --- | --- |
| dimethyl ether | 928, 1102, 1150, 1179, 1227, 1244 |
| ethanol | 812, 888, 1028, 1091, 1161, 1256, 1275 |

Table: Các dải đo được của những phân tử đơn lẻ, lấy từ [@cccbdbmethoxymethane2022] và [@cccbdbethanol2022].

Giờ hãy trở lại @fig:irn-opening. Trong phần này, chai A có các dải cao ở 1164, 1092 và 920 cm⁻¹. Dải nào cũng có một dải tương ứng trong hàng của dimethyl ether, ở 1179, 1102 và 928. Các khoảng cách là 15, 10 và 8 cm⁻¹. Chai B có 1050, 1088 và 880. Ethanol có 1028, 1091 và 888, nên các khoảng cách là 22, 3 và 8.

Hãy thử ghép ngược lại. Dải 920 của chai A cách dải gần nhất của ethanol 32 cm⁻¹, và dải 1050 của chai B cách dải gần nhất của ether 52. Vậy chai A chứa ether, và chai B chứa ethanol.

Không phải dải nào cũng giúp được. Ở gần 1450 cả hai ứng viên đều có dải, vì cả hai đều có nhóm CH₃. Một dải ở đó chẳng nói lên gì. Và ether có các dải ở 1150 và 1179, gần dải 1161 của ethanol. Những chỗ phân xử là khoảng trống của ether giữa 928 và 1102, nơi ethanol có dải 1028, và dải 928 của ether. *Trước khi so sánh, hãy hỏi các ứng viên khác nhau ở đâu, và chỉ nhìn vào đó.*

Hãy để ý điều mà ngay cả chương trình hoàn hảo cũng không làm được. Các vạch của nó lệch khỏi các dải đến 22 cm⁻¹, vì màng thì lạnh và rắn, và các phân tử trong đó chạm vào nhau. Một chương trình thật còn cộng thêm sai số của chính nó. Sau hệ số, sai số ấy lên đến 26 cm⁻¹ với formaldehyde. Ở những chỗ phân xử, hai ứng viên khác nhau từ 30 đến 50. Như thế là đủ, nhưng không dư bao nhiêu.

## Một con số cho độ giống nhau {#sec:irn-score}

Ta thấy điều ta mong được thấy. (Bạn đã mong chai A là ether, phải không?) Một con số thì không biết đến mong muốn ấy. Vì vậy ta cần một quy tắc biến hai đường cong thành một con số, và ta định ra quy tắc trước khi nhìn kết quả.

::: definition def:irn-likeness (Độ giống nhau của hai đường cong) {lean="none: một định nghĩa"}
Đọc cả hai đường cong ở cùng những chỗ. Gọi các chiều cao là $a_i$ và $b_i$. *Độ giống nhau* của chúng là
$$ L = \frac{\sum_i a_ib_i}{\sqrt{\sum_i a_i^2}\,\sqrt{\sum_i b_i^2}} . $$ {#eq:irn-likeness}
Nó bằng 1 với hai đường cong có cùng hình dạng và bằng 0 với hai đường cong không chồng lên nhau ở đâu cả. Chiều cao nói chung thì không quan trọng.
:::

```go file=examples/Q2/spectrum/spectrum.go region=likeness
// Likeness is 1 for two curves of the same shape and 0 for two that never overlap.
// The heights do not matter, because each curve is divided by its own size.
func Likeness(a, b []float64) float64 {
    var ab, aa, bb float64
    for i := range a {
        ab += a[i] * b[i]
        aa += a[i] * a[i]
        bb += b[i] * b[i]
    }
    return ab / math.Sqrt(aa*bb)
}
```

Quy tắc còn cần các thiết lập của nó. Chúng tôi đã viết ra những điều dưới đây trước khi có một đường cong tính được nào của hai phân tử, nên không ai nói được rằng chúng tôi chọn chúng cho vừa câu trả lời:

- phương pháp là B3LYP/6-31G*, và hệ số là 0,960;
- phạm vi đi từ 700 đến 1600 cm⁻¹;
- mỗi vạch được đặt hình chuông của @eq:irn-curve với bề rộng 40 cm⁻¹;
- mỗi hình dạng của ethanol được so riêng;
- mỗi chai nhận tên của ứng viên có độ giống nhau lớn hơn.

## Hai đường cong trên hai đường cong {#sec:irn-two-curves}

Giờ đến các vạch tính được. Chúng tôi nhân các sóng với 0,960, cho mỗi vạch bề rộng của nó, rồi đặt các đường cong dưới những đường đo được (@fig:irn-labels). Một trong ba hình dạng còn thiếu. Nguồn của các sóng có ethanol dạng gauche với HF/6-31G*, nhưng không có với B3LYP/6-31G*.

::: remark rem:irn-pair-to-come (Một hình dạng còn chưa đến)
Lần chạy của chính chúng tôi cho ethanol dạng gauche với B3LYP/6-31G* chưa kết thúc. Chúng tôi không đặt con số nào vào chỗ của nó. Trong mục này, chỗ nào bạn đọc thấy "ethanol" cạnh "B3LYP" thì đó chỉ là dạng anti.
:::

::: figure fig:irn-labels {fig=q2-10-labels-by-the-factor width=1}
Hai màng đo được và các đường cong tính được của dimethyl ether và của ethanol dạng anti. Các đường cong có từ các sóng B3LYP/6-31G* do người khác tính [@cccbdbwaves2022], với hệ số 0,960 và bề rộng 40 cm⁻¹.
:::

Hãy nhìn chai A trước. Ba dải cao của nó đứng ở 1164, 1092 và 920 cm⁻¹. Ba vạch mạnh nhất của ether tính được trong phạm vi này, sau khi nhân hệ số, đứng ở 1166, 1091 và 920. Không độ lệch nào lớn hơn 2 cm⁻¹. Như thế còn tốt hơn mức ta có quyền chờ đợi, vì với formaldehyde cùng hệ số ấy để lại đến 32.

Chai B thì không dễ dàng như vậy. Nó có 1050, 1088 và 880. Ethanol dạng anti có các vạch ở 1079 và 876, nhưng vạch mạnh nhất của nó đứng ở 1240, nơi màng không có dải cao nào. Và dải cao nhất của màng, ở 1050, cách vạch mạnh gần nhất, ở 1001, đến 49 cm⁻¹. Nếu chỉ nhìn bằng mắt thì bạn sẽ không kí tên dưới cái nhãn này.

Bây giờ đến quy tắc. Chương trình `10-labels` đọc các màng và các vạch tính được, rồi in ra độ giống nhau của từng cặp. Các từ đi kèm nó là thư mục, phương pháp, hệ số và bề rộng.

```text
$ go run ./Q2/cmd/10-labels ../data/Q2 B3LYP 0.96 40
bottle  dimethyl-ether  ethanol-anti
A                 0.68          0.20
B                 0.29          0.32
```

Theo quy tắc, chai A nhận tên dimethyl ether, và chai B nhận tên ethanol. Cả hai nhãn đều hợp với bảng các dải đo được. Nhưng hãy nhìn hai khoảng cách. Ở hàng thứ nhất, 0,68 đứng trước 0,20. Ở hàng thứ hai, 0,32 đứng trước 0,29, và như thế gần như là hoà. *Quy tắc lúc nào cũng cho một cái tên. Còn kẻ thắng dẫn trước bao xa thì chính bạn phải nói ra.*

## Con số ấy đáng giá bao nhiêu? {#sec:irn-score-limits}

Đã có người chọn một hệ số và một bề rộng. Kết quả có bị chọn theo chúng không? Phép thử ngay thẳng là thay đổi cả hai, rồi xem thứ tự có giữ nguyên không. @fig:irn-score có độ giống nhau với các bề rộng từ 5 đến 150 cm⁻¹.

::: figure fig:irn-score {fig=q2-10-score-of-a-pair width=1}
Độ giống nhau của mỗi chai với mỗi ứng viên, ở nhiều bề rộng. Trái: B3LYP/6-31G* với hệ số 0,960. Phải: HF/6-31G* với hệ số 0,899. Đường chấm đánh dấu bề rộng của quy tắc, 40 cm⁻¹. Mọi sóng đều do người khác tính [@cccbdbwaves2022].
:::

*Bề rộng.* Với B3LYP, chai A là ether ở mọi bề rộng. Chai B chỉ là ethanol khi bề rộng lớn hơn khoảng 27 cm⁻¹. Với các vạch hẹp hơn thì ether thắng ở đó. Hãy xem cả việc những hình chuông rộng làm gì: chúng chồng lên mọi thứ, nên các cặp sai được thêm điểm ở mỗi bước.

*Hệ số.* Ở bề rộng 40, chai A vẫn là ether với mọi hệ số từ 0,92 đến 1,00. Chai B là ethanol từ 0,960 đến 1,00, và với 0,955 hoặc nhỏ hơn thì nó chuyển sang ether. Vậy ta có thể đứng ra bảo đảm cho cái tên của chai A. Với chai B, quy tắc đã nói "ethanol", nhưng các thiết lập đã giúp một tay.

*Phương pháp.* Hãy lấy HF/6-31G* với hệ số riêng của nó, 0,899. Với phương pháp này, nguồn có cả ba hình dạng:

```text
$ go run ./Q2/cmd/10-labels ../data/Q2 HF 0.899 40
bottle  dimethyl-ether  ethanol-anti  ethanol-gauche
A                 0.26          0.23            0.30
B                 0.16          0.33            0.65
```

Bây giờ chai B là ethanol với khoảng cách rộng, và dạng gauche khớp với nó tốt gấp đôi dạng anti. Nhưng chai A lại nhận tên *sai*. Hartree-Fock đặt vạch mạnh nhất của ether ở 1213 cm⁻¹ sau khi nhân hệ số, cao hơn dải 1164 là 49. Hai hình chuông rộng 40 đứng cách nhau 49 thì hầu như không chồng lên nhau. Vì vậy cặp đúng thua một cặp sai, và cả ba con số đều nhỏ.

Bạn tin phương pháp nào? Đừng chọn phương pháp cho câu trả lời mà bạn thích. Hãy hỏi một phân tử đã biết. Sau hệ số tốt nhất của chính nó, Hartree-Fock còn để lại đến 37 cm⁻¹ ở formaldehyde, còn B3LYP đến 26 (@fig:irn-misfit). Đó là một lợi thế nhỏ cho B3LYP, trên một phân tử. Độ lớn của con số tốt nhất là một dấu hiệu tốt hơn. 0,68 nói rằng hai đường cong giống nhau. 0,30 nói rằng *không* ứng viên nào khớp, và khi ấy con số lớn nhất không phải là một cái tên.

Vậy phép tính đang đứng ở đây. Với chai A, cái tên là chắc chắn trong danh sách của chúng ta. Với chai B, ta có một trận thắng sít sao với phương pháp này và một trận thắng cách biệt với phương pháp kia. Cộng với các dải đo được ở @sec:irn-two-on-two thì đủ để gắn nhãn. Riêng phép tính với B3LYP thì chưa tự mình làm được điều đó. Dạng gauche có thể làm thay đổi chuyện này, và chúng tôi không biết theo hướng nào.

Còn ba giới hạn nữa, và bạn nên viết chúng cạnh mỗi con số:

- *Phạm vi.* Chúng tôi bỏ mọi thứ trên 1600. Nếu để cái gò của dải O-H trong phạm vi thì cặp đúng sẽ được một con số nhỏ hơn nhiều.
- *Các ứng viên.* Con số so hai ứng viên mà chúng tôi đã nêu tên. Nếu trong chai là một chất thứ ba thì chương trình vẫn in ra một con số lớn nhất. *Điểm số chọn ra kẻ khá nhất trong một danh sách. Nó không nói được danh sách ấy có đầy đủ không.*
- *Mẫu.* Các màng thì lạnh và rắn, còn các phân tử của chúng ta không có hàng xóm.

Điều gì sẽ làm bạn đổi ý? Hãy hỏi câu này trước khi kí tên dưới cái nhãn. Với chúng tôi, đó sẽ là một dải cao của chai A ở chỗ mà cả ether lẫn dải hoạ âm đều không có gì. Một phương pháp thứ hai đảo ngược thứ tự cũng là một lời cảnh báo. Chúng tôi đã gặp một phương pháp như thế, và đã phải nói vì sao không theo nó.

::: check chk:irn-change-mind
@fig:irn-check-mind có năm điều mà ai đó có thể tìm thấy sau khi bạn đã gắn lại các nhãn. Với mỗi điều: nó làm bạn chắc hơn, làm bạn ngờ, hay không nói lên gì?
:::

::: figure fig:irn-check-mind {fig=q2-10-check-what-would-change width=1}
Năm phát hiện.
:::
