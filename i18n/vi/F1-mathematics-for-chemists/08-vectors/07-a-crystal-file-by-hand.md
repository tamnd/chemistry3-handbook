---
title: Một tệp tinh thể, làm bằng tay
source: content/F1-mathematics-for-chemists/08-vectors/07-a-crystal-file-by-hand.md
source_hash: 912051fe
translator: agent:vi-2026-12
reviewed_by: ""
---

**Bài thực hành trên giấy.** Bạn cần trang này, một máy tính bỏ túi, giấy kẻ ô và một giờ. Trong @sec:axes-that-lean, chúng tôi đã đưa sẵn cho bạn các nguyên tử kề bên một nguyên tử oxygen trong nước đá. Bây giờ bạn chỉ có các dòng của tệp. Bạn tự làm ra các nguyên tử, và cuối cùng bạn hỏi xem tệp có đúng không.

## Đoán trước đã {#sec:vec-lab-guess}

Mỗi nguyên tử oxygen trong nước đá có bốn nguyên tử oxygen gần nhất, cách 2,76 Å. Hãy viết ra hai lời đoán.

1. Có bao nhiêu nguyên tử oxygen đứng kế tiếp, xa hơn một chút? Và ở khoảng cách nào?
2. Công thức là $\ce{H2O}$, và có bốn nguyên tử kề bên. Vậy quanh một nguyên tử oxygen có bao nhiêu H?

::: lab lab:vec-ice (Đọc một tệp tinh thể) {kind=data data=cod-1538173-ice}

**Các con số.** Hộp có $a = b$ = 4,506 Å, $c$ = 7,346 Å và các góc 90°, 90°, 120° [@goto1990]. Tệp có ba nguyên tử. "Một nửa" nghĩa là chỗ ấy có nguyên tử trong một nửa số trường hợp.

| Nguyên tử | $x$ | $y$ | $z$ | có nguyên tử |
| --- | ---: | ---: | ---: | --- |
| O1 | 1/3 | 2/3 | 0,0618 | luôn luôn |
| H1 | 1/3 | 2/3 | 0,198 | một nửa |
| H2 | 0,437 | 0,874 | 0,028 | một nửa |

Tệp có 24 *phép dời*. Mỗi phép làm ra một chỗ mới từ một chỗ cũ. Bạn chỉ cần sáu phép sau:

| Phép | $x$ thành | $y$ thành | $z$ thành |
| --- | --- | --- | --- |
| A | $x$ | $y$ | $z$ |
| B | $-x$ | $-y$ | $z + 1/2$ |
| C | $-x$ | $-y$ | $-z$ |
| D | $x$ | $y$ | $-z - 1/2$ |
| E | $-y$ | $x - y$ | $z$ |
| F | $-x + y$ | $-x$ | $z$ |

**Việc của bạn.**

1. **Bốn nguyên tử oxygen.** Áp dụng A, B, C và D cho O1. Khi một phần là số âm hoặc lớn hơn 1, hãy cộng hoặc trừ 1 cho đến khi nó nằm giữa 0 và 1 (@rem:vec-next-box). Hộp có bốn nguyên tử nào?
2. **Bắt đầu từ chỗ khác.** Lấy nguyên tử mà D đã cho bạn. Tìm bốn nguyên tử kề bên của nó bằng @eq:vec-metric. Bạn phải nhìn vào các hộp bên cạnh. Nguyên tử có liên kết thẳng đứng nằm phía trên hay phía dưới nó?
3. **Những nguyên tử kế tiếp.** Trở lại O1. Mọi nguyên tử oxygen có cùng $z$ nằm trên một tầng. Trên tầng này, nguyên tử gần nhất ở cách bao xa? Có bao nhiêu nguyên tử ở khoảng cách ấy? Sau đó, tính khoảng cách từ O1 đến (2/3; 1/3; 0,5618), và tìm mọi nguyên tử khác giống như nó.
4. **Các chỗ của hydrogen.** Áp dụng A, E và F cho H2. Tính khoảng cách từ O1 đến ba chỗ ấy, và từ O1 đến H1.
5. **Đếm.** Cả 24 phép cùng nhau làm ra 4 chỗ từ H1 và 12 chỗ từ H2. Trong hộp có bao nhiêu nguyên tử hydrogen? Công thức có khớp không?
6. **Thử lại cái tệp.** Các tác giả cho khoảng cách từ O đến H trong phần tóm tắt của bài báo. Nó là 0,82(3) Å dọc theo cạnh $c$ và 0,85(2) Å theo ba hướng còn lại. Số trong ngoặc là độ không chắc chắn của chữ số cuối. Hãy so sánh với kết quả của bạn.

:::

Hãy dừng ở đây cho đến khi trang giấy của bạn đã kín. Bước 6 có một điều bất ngờ, và tự mình tìm ra thì vui hơn.

## So sánh {#sec:vec-lab-compare}

**Bốn nguyên tử oxygen.** A cho (1/3; 2/3; 0,0618), B cho (2/3; 1/3; 0,5618), C cho (2/3; 1/3; 0,9382) và D cho (1/3; 2/3; 0,4382). Một dòng của tệp và bốn quy tắc ngắn đã làm ra cả cái hộp.

**Bắt đầu từ chỗ khác.** Nguyên tử do D cho có O1 ngay phía dưới nó, cách 2,765 Å. Ba nguyên tử còn lại ở cách 2,755 Å, cao hơn nó một chút: (2/3; 1/3; 0,5618), (−1/3; 1/3; 0,5618) và (2/3; 4/3; 0,5618). Vậy tứ diện này lộn ngược. Cả bốn nguyên tử của hộp có xung quanh như nhau, và hai trong số đó thì lộn ngược.

**Những nguyên tử kế tiếp.** Trên tầng của O1, nguyên tử oxygen gần nhất cách một cạnh, tức là 4,506 Å. Có sáu nguyên tử như thế, vì $x^2 + y^2 - xy = 1$ với các bước (1; 0), (0; 1), (1; 1) và các bước ngược lại. Với (2/3; 1/3; 0,5618), các hiệu là 1/3, −1/3 và 1/2, và
$$ d^2 = \frac{\qty{4.506}{}^2}{3} + \frac{\qty{7.346}{}^2}{4} = \qty{6.768}{} + \qty{13.491}{} = \qty{20.259}{}, \qquad d = \qty{4.501}{Å}. $$
Có ba nguyên tử như thế ở phía trên và ba ở phía dưới. Tất cả là mười hai, cách 4,50 đến 4,51 Å, và nguyên tử thứ mười ba ở cách 4,58 Å.

Vì sao lại là mười hai? Mỗi nguyên tử trong bốn nguyên tử kề bên có thêm ba nguyên tử kề bên của riêng nó, và $4 \times 3 = 12$. @fig:vec-second-ring vẽ chúng. Và khoảng cách phải gần bằng 4,50 Å: theo định lí côsin, hai bước 2,755 Å với góc của tứ diện kết thúc ở đó.

::: figure fig:vec-second-ring {fig=f1-08-second-ring width=0.9 interactive=ice-walk}
Một nguyên tử oxygen của nước đá, bốn nguyên tử kề bên, và mười hai nguyên tử kề bên của bốn nguyên tử ấy. Mọi đường đều dài 2,76 Å.
:::

**Các chỗ của hydrogen.** Từ H2, bạn được (0,437; 0,874; 0,028), (0,126; 0,563; 0,028) và (0,437; 0,563; 0,028). Cả ba cách O1 0,846 Å. H1 ở ngay phía trên, và hiệu của $z$ cho $0{,}1362 \times 7{,}346 = \qty{1.001}{Å}$. Vậy quanh một nguyên tử oxygen có *bốn* chỗ cho hydrogen, mỗi chỗ hướng về một nguyên tử kề bên.

**Đếm.** Hộp có 4 + 12 = 16 chỗ, và mỗi chỗ chỉ có nguyên tử một nửa số trường hợp. Như vậy là 8 nguyên tử hydrogen cho 4 nguyên tử oxygen. Công thức khớp. @fig:vec-half-hydrogens cho thấy "một nửa" nghĩa là gì. Trên mỗi đường nối hai nguyên tử oxygen có hai chỗ, và một nguyên tử hydrogen. Nó ở gần đầu này hoặc gần đầu kia. Quanh mỗi nguyên tử oxygen, hai trong bốn chỗ có nguyên tử, và đó là một phân tử nước. Các tác giả đã dùng mô hình này, và họ gọi nó là mô hình nửa hydrogen. Hai chỗ nào có nguyên tử thì mỗi hộp một khác, còn tia X thấy trung bình của mọi hộp.

::: figure fig:vec-half-hydrogens {fig=f1-08-half-hydrogens width=1}
(a) Điều mà tệp nói: bốn chỗ quanh một nguyên tử oxygen, mỗi chỗ có một nửa. (b) Một phân tử trong một hộp: hai chỗ có nguyên tử, và hai nguyên tử kề bên còn lại đưa hydrogen của chúng tới.
:::

## Một dòng không khớp {#sec:vec-lab-misfit}

Bây giờ đến bước 6. Với ba hướng xiên, tệp cho 0,846 Å, còn bài báo nói 0,85(2) Å. Tốt. Với hướng thẳng đứng, tệp cho 1,001 Å, còn bài báo nói 0,82(3) Å. Hiệu gấp sáu lần độ không chắc chắn (@fig:vec-two-distances).

::: figure fig:vec-two-distances {fig=f1-08-two-distances width=0.85}
Hai khoảng cách từ O đến H, lấy từ tệp và từ phần tóm tắt của bài báo. Các vạch cho thấy độ không chắc chắn mà các tác giả nêu.
:::

Bạn có tính sai không? Hãy kiểm tra một lần nữa: hai phần là 0,0618 và 0,198, và cạnh là 7,346 Å. Không có mấy chỗ để mà sai. Muốn được 0,82 Å thì H1 phải có $z = 0{,}0618 + 0{,}82/7{,}346 = 0{,}173$, mà tệp ghi 0,198.

Vậy tệp và phần tóm tắt không khớp nhau. Bên nào đúng? Chúng tôi không biết. Chúng tôi đã đọc tệp và phần tóm tắt, chứ chưa đọc cả bài báo. Có lẽ một chữ số đã bị chép sai. Có lẽ tệp lấy vị trí ấy từ một phép tính khác. Với các nguyên tử oxygen thì điều này không ảnh hưởng gì, và mọi khoảng cách của ta giữa chúng vẫn đúng.

Nhưng hãy nhìn lại việc bạn đã làm. Bạn có một tệp từ một bộ sưu tập nghiêm túc và một bài báo từ một tạp chí nghiêm túc, và chỉ bằng một phép trừ, bạn đã tìm ra một chỗ chúng không khớp. Bạn có thể thử như thế với mọi tệp mà bạn tải về, và việc ấy chỉ mất một phút.

Còn vì sao ngay cả 0,85 Å cũng ngắn hơn liên kết? Phân tử nước tự do có 0,958 Å (@ex:vec-water). Tia X bị các electron tán xạ. Electron duy nhất của nguyên tử hydrogen bị kéo vào trong liên kết, về phía oxygen, nên tia X thấy hydrogen gần quá. Neutron thì thấy hạt nhân, và với neutron, khoảng cách ra dài hơn. Các tác giả có nói điều này trong phần tóm tắt.

## Nếu bạn muốn làm thêm {#sec:vec-lab-more}

Hãy xem phép E như một cái bảng. Bước đơn vị (1; 0) đi đến (0; 1), và (0; 1) đi đến (−1; −1). Hãy vẽ các trục nghiêng và hai mũi tên. Mặt đáy đã quay một góc bao nhiêu? Sau đó, hãy thử các phép B, C và D bằng tích hỗn tạp của các cột. Phép nào bạn làm được với một mô hình cầm trong tay, và phép nào cần một tấm gương? (E là phép quay 120°, và với các trục nghiêng, bảng của nó chỉ có 0, 1 và −1. B là phép quay 180° cùng một bước lên trên. C và D có tích hỗn tạp −1.)
