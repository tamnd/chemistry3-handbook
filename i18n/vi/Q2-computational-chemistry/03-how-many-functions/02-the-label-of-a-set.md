---
title: Cái nhãn của một bộ hàm
source: content/Q2-computational-chemistry/03-how-many-functions/02-the-label-of-a-set.md
source_hash: "1b41a2fa"
translator: agent:vi-2026-12
reviewed_by: ""
---

STO-3G, 6-31G\*, cc-pVTZ, aug-cc-pVQZ, def2-TZVP. Chúng trông như tên các loại ốc vít trong một cuốn catalô, và chúng cũng hoạt động như vậy. Mỗi chữ cho bạn biết một điều, và với một cây bút chì, bạn có thể biến cái tên thành số hàm.

## Zeta: mỗi lớp có mấy hàm {#sec:bas-zeta}

Nguyên tử oxygen có electron trong các orbital 1s, 2s và 2p. Bộ hàm nhỏ nhất còn có nghĩa có một hàm cho mỗi orbital ấy: một cho 1s, một cho 2s và ba cho 2p. Nguyên tử hydrogen được một hàm. Đó là một bộ *tối thiểu*, và STO-3G là bộ được biết đến nhiều nhất.

Trong một bộ như thế, mỗi nguyên tử có một cỡ và không đổi được. Nhưng một nguyên tử hydrogen cạnh oxygen có đám mây chặt hơn một nguyên tử hydrogen cạnh carbon. Vậy hãy cho lớp ấy hai hàm, một hàm chặt và một hàm rộng. Trọng số dồn về hàm chặt thì đám mây co lại. Trọng số dồn về hàm rộng thì nó phồng ra.

::: definition def:bas-zeta (Zeta kép, zeta ba) {lean="none: một từ để gọi một số hàm"}
Một bộ hàm có chất lượng *zeta kép* nếu nó có hai hàm cho mỗi orbital của lớp ngoài, và chất lượng *zeta ba* nếu nó có ba hàm.
:::

Zeta là chữ $\zeta$, kí hiệu cũ cho độ rộng của một hàm như thế. Lớp trong thường chỉ giữ một bó, vì nó không làm gì trong một phản ứng. Một bộ như vậy gọi là bộ *tách*: lớp ngoài được tách thành nhiều phần, còn lớp trong thì không.

## Tháo rời một cái nhãn {#sec:bas-label}

::: figure fig:bas-label {fig=q2-03-label-taken-apart width=1}
Hai cái nhãn được tháo rời. Bên trên là 6-31G\* theo cách viết của nhóm Pople: các con số là số hình chuông. Bên dưới là aug-cc-pVTZ theo cách viết của nhóm Dunning: các chữ cái là từ viết tắt.
:::

**Cái nhãn thứ nhất đếm hình chuông.** Trong 6-31G\*, đứng trước dấu gạch nối là lớp trong: một bó 6 hình chuông. Đứng sau nó là lớp ngoài: một bó 3 hình chuông và một hình chuông đơn. Hai chữ số nghĩa là hai hàm, vậy đây là zeta kép. G chỉ các đường cong hình chuông, còn gọi là hàm Gauss, theo tên Gauss. Ngôi sao thêm một bộ hàm thuộc loại cao hơn kế tiếp vào mỗi nguyên tử, trừ hydrogen và helium. Ngôi sao thứ hai làm điều đó cho hydrogen. Một dấu cộng thêm một hàm rộng vào mỗi nguyên tử nặng, dấu cộng thứ hai thêm một hàm rộng vào mỗi hydrogen [@wikipediabasis2026].

**Cái nhãn thứ hai đếm lớp.** Trong aug-cc-pVTZ, hai chữ cc nghĩa là *correlation consistent* (nhất quán về tương quan): bộ hàm được làm cho những phương pháp tính đến việc các electron tránh nhau. Chữ p là *polarized* (có hàm phân cực), V là *valence*, tức lớp ngoài, và TZ là zeta ba. Thay cho T có thể là D, Q, 5 hoặc 6. Chữ aug, viết tắt của *augmented* (được bổ sung), thêm vào mỗi nguyên tử một hàm rộng của mỗi loại.

Các ngôi sao và các hàm rộng để làm gì? @sec:bas-leaning sẽ cho bạn biết. Ở đây ta chỉ đếm chúng.

## Đếm {#sec:bas-count}

Hàm loại s thì tròn, và chỉ có một. Loại p có ba hướng, d có năm, f có bảy và g có chín. Một bộ hàm được viết thành một danh sách các loại: 3s2p1d nghĩa là ba hàm loại s, hai bộ p và một bộ d, cộng lại là $3 + 2 \times 3 + 1 \times 5 = 14$ hàm.

::: figure fig:bas-functions-on-oxygen {fig=q2-03-functions-on-oxygen width=1 interactive=functions-on-oxygen}
Các hàm trên một nguyên tử oxygen trong cái thang của Dunning, vẽ thành những đám mây nhỏ nhìn từ một phía. Mỗi hàng là một loại, và mỗi cột thêm một lớp nữa. Màu là dấu của hàm.
:::

| Bộ hàm | Oxygen | Số hàm | Hydrogen | Số hàm | Nước |
| --- | --- | --- | --- | --- | --- |
| STO-3G | 2s1p | 5 | 1s | 1 | 7 |
| 6-31G | 3s2p | 9 | 2s | 2 | 13 |
| 6-31G\* | 3s2p1d | 14 | 2s | 2 | 18 |
| cc-pVDZ | 3s2p1d | 14 | 2s1p | 5 | 24 |
| def2-TZVP | 5s3p2d1f | 31 | 3s1p | 6 | 43 |
| cc-pVTZ | 4s3p2d1f | 30 | 3s2p1d | 14 | 58 |
| cc-pVQZ | 5s4p3d2f1g | 55 | 4s3p2d1f | 30 | 115 |

Table: Số hàm của oxygen, hydrogen và nước trong bảy bộ hàm. Đếm với năm hàm loại d.

::: example ex:bas-count (Các hàm của ethanol)
*Ethanol, $\ce{C2H5OH}$, có bao nhiêu hàm trong bộ cc-pVTZ?*

*Các nguyên tử.* Hai nguyên tử carbon, một nguyên tử oxygen và sáu nguyên tử hydrogen. Carbon và oxygen nằm cùng một hàng trong bảng tuần hoàn, nên chúng nhận những loại hàm như nhau.

*Các nguyên tử nặng.* Mỗi nguyên tử có $4 + 3 \times 3 + 2 \times 5 + 1 \times 7 = 30$ hàm, cả ba là 90.

*Các nguyên tử hydrogen.* Mỗi nguyên tử có $3 + 2 \times 3 + 1 \times 5 = 14$ hàm, cả sáu là 84.

*Cộng lại.* 174 hàm. Gần một nửa nằm trên các nguyên tử hydrogen, những nguyên tử nhỏ nhất trong phân tử.

*Cái giá.* Trong bộ STO-3G, ethanol có $3 \times 5 + 6 = 21$ hàm. Một bước tăng theo $K^4$ thì lâu gấp $(174/21)^4 = 4700$ lần.
:::

::: figure fig:bas-count-water {fig=q2-03-count-for-water width=1}
Nước trong năm bộ hàm, từng hàm một. Mỗi chấm là một hàm. Các cột là các loại.
:::

Trong việc đếm này có một cái bẫy. Với 6-31G\*, một số chương trình dùng sáu hàm loại d thay vì năm. Khi đó nước có 19 hàm chứ không phải 18, và năng lượng khác đi một chút. Vậy hai chương trình có thể không khớp nhau về một bộ hàm cùng tên. Số hàm nằm gần đầu mỗi kết quả in ra, và rất đáng liếc qua.

## Ba họ {#sec:bas-families}

::: figure fig:bas-families {fig=q2-03-families-of-sets width=1}
Ba họ bộ hàm: ai làm ra chúng, để làm gì, và đọc cỡ của chúng thế nào.
:::

Các bộ của nhóm Pople nhỏ và cũ. Bài báo có 6-31G ra đời năm 1972 [@hehre1972]. Chúng tốt cho cái nhìn đầu tiên, và rất nhiều bài báo cũ dùng chúng.

Các bộ của Dunning, năm 1989, có một kế hoạch [@dunning1989]. Mỗi bậc của cái thang thêm cùng lúc tất cả các loại hàm làm năng lượng hạ xuống một lượng xấp xỉ nhau. Nhờ vậy các bước tạo thành một dãy đều đặn, và người ta đoán được dãy ấy kết thúc ở đâu. @sec:bas-end sống nhờ điều này.

Các bộ của Weigend và Ahlrichs, có tên bắt đầu bằng def2, được làm cho gần như cả bảng tuần hoàn. Chúng đã được thử trên hơn 300 phân tử, về năng lượng liên kết, moment lưỡng cực và cấu trúc, bằng HF, bằng một phiếm hàm và bằng MP2 [@weigend2005]. Khi làm việc với các phiếm hàm, chúng là một lựa chọn quen thuộc.

::: figure fig:bas-same-count {fig=q2-03-same-count-two-energies width=1}
Số hàm như nhau mà năng lượng khác nhau. Nước tính bằng HF trong hai bộ có 13 hàm và trong ba bộ có 24 hàm, ở cùng một hình dạng. Chúng tôi tự tính.
:::

::: example ex:bas-same-count (Mười ba và mười ba)
*3-21G và 6-31G đều có 13 hàm cho nước. Các năng lượng tính bằng HF khác nhau bao nhiêu?*

*Các năng lượng.* −75,58541 $E_\mathrm{h}$ trong 3-21G và −75,98397 $E_\mathrm{h}$ trong 6-31G.

*Hiệu số.* 0,39856 $E_\mathrm{h}$, tức $0{,}39856 \times 2625{,}5 = 1046$ kJ/mol. Nó lớn hơn cả 974,8 kJ/mol cần để xé một phân tử nước thành ba nguyên tử [@karton2011].

*Lí do.* Lớp trong có một bó 3 hình chuông trong bộ này và 6 hình chuông trong bộ kia. Một bó tốt hơn ở sát hạt nhân làm năng lượng toàn phần hạ xuống rất nhiều.

*Có quan trọng không?* Với phần lớn các câu hỏi thì không. Lớp trong trước và sau phản ứng giống nhau, nên sai số này triệt tiêu. Số hàm không phải là thước đo chất lượng, và năng lượng toàn phần cũng không.
:::

## Một chương trình biết đếm {#sec:bas-program}

Danh sách các loại là một ngôn ngữ nhỏ, và một chương trình đọc được nó.

```go file=examples/Q2/sets/sets.go region=count
// Count adds up a list of kinds such as "3s2p1d".
// One s is 1 function, one p 3, one d 5, one f 7, one g 9.
func Count(kinds string) (int, error) {
    total := 0
    for i := 0; i+1 < len(kinds); i += 2 {
        many := int(kinds[i] - '0')
        kind := strings.IndexByte("spdfg", kinds[i+1])
        if many < 1 || many > 9 || kind < 0 {
            return 0, fmt.Errorf("cannot read %q", kinds[i:i+2])
        }
        total += many * (2*kind + 1)
    }
    return total, nil
}
```

Chạy từ thư mục `examples`:

```text
$ go run ./Q2/cmd/03-sets
STO-3G     water   7  ethane  16
6-31G      water  13  ethane  30
6-31G*     water  18  ethane  40
cc-pVDZ    water  24  ethane  58
def2-TZVP  water  43  ethane  98
cc-pVTZ    water  58  ethane 144
cc-pVQZ    water 115  ethane 290
```

::: check chk:bas-count
1. Điền vào các chỗ trống của @fig:bas-check-ethanol.
2. Số 3, số 1 và ngôi sao của 6-31G\* nghĩa là gì?
3. Một nguyên tử oxygen có bao nhiêu hàm trong bộ 6-311G? Các loại là 4s3p.
4. Trong những bộ sau, bộ nào có hàm loại p trên hydrogen: 6-31G\*, 6-31G\*\*, cc-pVDZ, STO-3G?
:::

::: figure fig:bas-check-ethanol {fig=q2-03-check-count-for-ethanol width=0.95}
Dành cho câu 1 của @chk:bas-count. Số hàm của ethanol trong bốn bộ, có vài chỗ để trống.
:::
