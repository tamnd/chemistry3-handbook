---
title: Ánh sáng nào?
source: content/A1-quantitative-analysis/10-colour-and-concentration/03-which-light.md
source_hash: 0dc97b81
translator: agent:vi-2026-12
reviewed_by: ""
---

Một con mắt nói "bằng nhau" được phép nhìn mọi màu cùng một lúc. Một cái máy nói "0,413" thì không được, vì mỗi màu có $\varepsilon$ của riêng nó. Vậy phải có người chọn một ánh sáng. Ánh sáng nào là tốt nhất, và nó phải tinh khiết đến đâu?

## Một chất màu tự vẽ chân dung mình {#sec:bee-spectrum}

Hãy cho ánh sáng của từng màu, lần lượt, đi qua cùng một chất lỏng xanh lam, và mỗi lần ghi lại độ hấp thụ. Đường cong bạn nhận được là một *phổ*, và @fig:bee-spectrum có một phổ thật. Chất màu là xanh methylene, thứ mà các phòng thí nghiệm dùng để nhuộm tế bào và các bệnh viện dùng làm thuốc. Scott Prahl đã đo nó trong nước, và ông đưa lên mạng một giá trị cho mỗi hai nanômét, để ai cũng dùng được [@prahlmb].

::: figure fig:bee-spectrum {fig=a1-10-spectrum-and-colour width=1}
Xanh methylene trong nước, 10 µmol/L trong một cuvette 1 cm. Chất màu lấy ánh sáng đỏ, với đỉnh ở gần 664 nm. Ánh sáng xanh lam, gần 450 nm, đi qua gần như nguyên vẹn, và đó là ánh sáng mà bạn thấy. Cái răng nhỏ ở 656 nm cũng có trong bảng của nguồn; một chất màu trong nước không có dải nào hẹp như thế, nên có lẽ nó đến từ phép đo. Các màu dưới trục gần với màu thật. Số liệu từ [@prahlmb].
:::

Hãy đọc bức hình từ phải sang trái. Ở 760 nm chất màu không làm gì. Ở 664 nm nó lấy bốn phần năm ánh sáng. Ở 450 nm nó cho 97 phần trong một trăm đi qua. Ánh sáng trắng thiếu phần đỏ thì trông xanh lam. Vậy nếu bạn muốn đo một chất màu *xanh lam*, bạn phải nhìn bằng ánh sáng *đỏ*. Người mới học hay chọn màu mà mình thấy. Đó là ánh sáng mà chất màu không động đến: ở 450 nm, chất màu gấp đôi chỉ làm ánh sáng đổi từ 97 thành 95 phần.

Điều này cho lí do thứ nhất để chọn đỉnh của đường cong. Ở đó mỗi phân tử bắt được nhiều nhất, và lượng nhỏ nhất gây ra thay đổi lớn nhất.

## Đỉnh hay sườn {#sec:bee-top}

Có một lí do thứ hai, và đó là lí do tốt hơn. Một cái núm trên máy không bao giờ đứng đúng ở chỗ nó nói. Giả sử nó sai 1 nm. Điều đó gây ra gì?

Ở đỉnh thì đường cong nằm ngang. Giữa 660 và 670 nm, tức là cả 10 nm, hệ số của xanh methylene chỉ thay đổi trong vòng 4 phần trăm. Trên sườn, ở 685 nm, nó giảm 8 phần trăm cho *mỗi* nanômét. @fig:bee-top-or-flank cho thấy cùng một lỗi nhỏ ở cả hai chỗ.

::: figure fig:bee-top-or-flank {fig=a1-10-top-or-flank width=1}
Cùng một lỗi 2 nm ở đỉnh và trên sườn của xanh methylene. Ở đỉnh, số chỉ hầu như không nhúc nhích. Trên sườn nó thay đổi 15 phần trăm. Số liệu từ [@prahlmb], với những đoạn thẳng nối các điểm.
:::

Vậy lời khuyên thông thường là: *hãy đo ở đỉnh của một dải rộng.* Đó là lời khuyên tốt chứ không phải là một định luật. Nếu có một chất màu thứ hai cũng lấy ánh sáng ấy thì hãy rời đỉnh và đi đến một chỗ mà người hàng xóm im lặng. Nếu chất lỏng quá tối ở đỉnh thì một dải thấp hơn có thể là lựa chọn tốt hơn. Khi rời đỉnh, bạn trả giá bằng một cái núm phải chỉnh cẩn thận hơn, và bằng chủ đề của phần tiếp theo.

## Không ánh sáng nào có một màu {#sec:bee-slit}

Một cái máy làm ra một màu từ ánh sáng trắng bằng một lăng kính hay một cách tử, là những thứ xoè ánh sáng ra như cái quạt, và bằng một cái *khe*, là thứ cắt một miếng nhỏ ra khỏi cái quạt. Một khe hẹp cho một dải màu hẹp đi qua. Nhưng không bao giờ là một màu duy nhất: một cái khe không có bề rộng thì không cho ánh sáng nào. Bề rộng của dải ấy, tính bằng nanômét, được gọi là *bề rộng dải*. Các máy tốt đạt 0,2 đến 3 nm [@harveyac21spec]. Một cái điện thoại với tấm lọc màu có chừng 100.

Vì sao điều này quan trọng? Vì đầu dò cộng các *ánh sáng*, mà chỉ độ hấp thụ mới tỉ lệ với chất màu. Hãy nghĩ đến một dải có hai màu mạnh bằng nhau. Với màu này chất lỏng có $A = 1$ và với màu kia $A = 0{,}5$. Các ánh sáng là 10 và 31,6 phần trong một trăm, trung bình là 20,8, và đó là một độ hấp thụ 0,68. Trung bình của hai độ hấp thụ thì phải là 0,75. Ánh sáng nào đi qua dễ thì có tiếng nói to hơn, và số chỉ bị thấp.

Bây giờ hãy làm chất lỏng đậm gấp đôi. Hai độ hấp thụ là 2 và 1, các ánh sáng là 1 và 10, trung bình của chúng là 5,5, và $A = 1{,}26$. Hai lần 0,68 thì phải là 1,36. Vậy số chỉ không chỉ nằm quá thấp. Nó *tụt lại*, ngày càng nhiều, và đường thẳng bị cong.

::: figure fig:bee-slit {fig=a1-10-slit-wide-slit-narrow width=1}
Ba dải ánh sáng trên phổ của xanh methylene, và chúng làm gì với đường thẳng. Một dải 20 nm ở đỉnh cho số chỉ thấp đi 4 đến 5 phần trăm, và đường của nó gần như thẳng. Cũng dải ấy trên sườn thì làm đường thẳng bị cong. Một dải 2 nm trên sườn thì tốt. Tính từ số liệu của [@prahlmb]; ánh sáng được coi là mạnh như nhau trong cả dải.
:::

Bảng dưới đây có các con số của @fig:bee-slit. Ở hàng đầu là độ hấp thụ mà ánh sáng một màu, ở giữa dải, sẽ cho. Hãy nhìn cột cuối. Ở đỉnh, số chỉ thấp đi 4,6 phần trăm với dung dịch đậm nhất và 4,1 phần trăm với dung dịch loãng nhất. Đó là một độ dốc nhỏ hơn một chút, và chẳng ai phiền lòng: bạn tự đo độ dốc của mình. Trên sườn, cũng cái khe ấy bắt đầu cao hơn 1 phần trăm và kết thúc thấp hơn 28 phần trăm.

| Dải | $A = 0{,}25$ | $A = 0{,}5$ | $A = 1$ | $A = 1{,}5$ | $A = 2$ |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 nm ở 665 nm | 0,250 | 0,500 | 1,000 | 1,500 | 2,000 |
| 20 nm ở 665 nm | 0,240 | 0,479 | 0,957 | 1,434 | 1,909 |
| 2 nm ở 685 nm | 0,250 | 0,499 | 0,998 | 1,494 | 1,990 |
| 20 nm ở 685 nm | 0,253 | 0,474 | 0,848 | 1,164 | 1,447 |

::: figure fig:bee-slit-slider {fig=a1-10-slit-slider interactive=slit-slider width=1}
Hãy mở khe và nhìn đường thẳng. Trong bản in bạn thấy các dải 2, 10, 20 và 40 nm ở 685 nm. Trong bản web bạn chọn bề rộng của dải và chỗ của nó trên phổ của xanh methylene.
:::

Hẹp đến đâu thì đủ hẹp? Hãy so dải của ánh sáng với dải của *chất màu*. Sách giáo khoa của Harvey nói rằng một phần mười là đủ tốt [@harveyac21spec]. Những người ở Cục Tiêu chuẩn Quốc gia (National Bureau of Standards) của Hoa Kỳ, nơi làm ra các dung dịch để người khác thử máy của mình, đã tính điều đó cho một dải có hình quả chuông thông thường [@nbs26054]. Với một phần mười, số chỉ ở đỉnh thấp đi 0,5 phần trăm, và với một phần hai mươi thì 0,1 phần trăm. Với phần lớn chất màu trong nước, có dải rộng 50 nm hoặc hơn, một khe 2 đến 5 nm là ổn. Với những vạch sắc của nguyên tử trong ngọn lửa thì cách này vô vọng, và chúng cần một loại đèn khác (Tập A3).

Cái khe cũng là một cuộc mặc cả. Hẹp thì cho một đường thẳng, nhưng cho ít ánh sáng, nên các chữ số cuối bắt đầu nhảy. Rộng thì cho nhiều ánh sáng và một chỗ cong. Bạn mở nó đến chừng nào chất màu còn cho phép, và không hơn.

## Phần mà cuvette không có mẫu lấy đi {#sec:bee-blank}

Chất lỏng đứng trong một cái hộp nhỏ có hai thành trong suốt, gọi là *cuvette*. Bên trong nó thường rộng 1 cm. Các thành hắt một ít ánh sáng trở lại, nước lấy một ít, và mọi thứ khác mà bạn thêm vào cũng vậy. Tất cả những điều này không dính dáng gì đến chất màu. Vì vậy trước hết bạn đo một cuvette có đủ mọi thứ trừ chất màu, và gọi ánh sáng của nó là 100 phần trăm. Cuvette này là *mẫu trắng*.

::: figure fig:bee-blank {fig=a1-10-cuvette-and-blank width=1}
Mẫu trắng đi trước. Những gì nó mất, ở các thành và trong nước, thì mẫu cũng mất. Thương của hai ánh sáng thuộc về chất màu.
:::

::: example ex:bee-blank (Chuyện gì xảy ra khi không có mẫu trắng)
Năm 1977 Cục Tiêu chuẩn Quốc gia (National Bureau of Standards) đo các dung dịch potassium dichromate ở 235 nm, so với không khí [@nbs26054, p. 16]. Cuvette có dung môi cho 88,925 phần trăm đi qua. Dung dịch loãng nhất cho 50,060 phần trăm đi qua, và dung dịch đậm nhất 4,958 phần trăm.

*Có mẫu trắng*, dung dịch loãng nhất có $T = 50{,}060/88{,}925 = 56{,}295$ phần trăm, vậy $A = 0{,}2495$. *Không có mẫu trắng*, $A = -\log_{10} 0{,}50060 = 0{,}3005$. Như thế là nhiều quá 20 phần trăm.

Dung dịch đậm nhất có $A = 1{,}2537$ khi có mẫu trắng và 1,3047 khi không có, nhiều quá 4 phần trăm.

Trong cả hai trường hợp, chênh lệch là 0,051, độ hấp thụ của cuvette không có mẫu. Độ hấp thụ thì cộng với nhau, nên một mẫu trắng bị quên thêm cùng một lượng vào mỗi số, và nó làm hại những dung dịch nhạt nhiều nhất.
:::

Bây giờ bạn thấy phải đối xử với một cuvette thế nào. Một dấu tay trên thành là một độ hấp thụ mà chỉ một trong hai phép đo có. Vì vậy hãy cầm cuvette ở các mặt nhám, lau các mặt trong bằng giấy mềm, và mỗi lần đặt vào thì quay cùng một mặt về phía đèn. Thuỷ tinh thường và nhựa lấy ánh sáng dưới khoảng 300 nm, và ở đó cuvette phải làm bằng thạch anh [@harveyac21spec].

Một mẫu trắng lấy đi những gì *cộng vào*. Nó không sửa được những gì mà một thứ nước dùng gây ra cho chính chất màu, và nó không lấy đi được một màu chỉ có trong mẫu. Chương 11 nói về cả hai điều này.

## Một chất màu, hai phổ? {#sec:bee-two-spectra}

Trong @fig:bee-two-spectra bạn thấy hai bức hình, mỗi bức có hai đường cong. Một cặp là cùng một chất màu hai lần, ở hai nồng độ. Cặp kia là hai chất màu. Cặp nào là cặp nào?

::: figure fig:bee-two-spectra {fig=a1-10-one-dye-two-spectra width=1}
Trái và phải: mỗi bên hai dung dịch. Phía dưới: cũng các đường cong ấy, mỗi đường chia cho giá trị cao nhất của chính nó. Một cặp trở thành một đường, và cặp ấy là một chất màu. Các chất màu do chúng tôi đặt ra.
:::

Độ cao không phải là dấu hiệu của một chất, vì độ cao cho biết có bao nhiêu chất. Hình dạng mới là dấu hiệu. Nếu *ở mọi bước sóng* đường này bằng đường kia nhân với cùng một số thì đó có thể là cùng một chất màu. Hãy chia hai đường cong cho nhau, từng điểm một: một chất màu cho một đường nằm ngang. Trong một nghiên cứu ở Valencia, 25 đến 40 phần trăm sinh viên không thấy rằng hai đường như thế có thể là một chất màu ở hai nồng độ [@domenech2010]. Lỗi này còn dễ mắc theo một cách nữa. Nếu bức hình vẽ $T$ chứ không vẽ $A$ thì các đường của một chất màu *không* khác nhau một thừa số, và khi đó chẳng có gì khớp.

::: check chk:bee-choose-a-light
@fig:bee-check-light có phổ của hai chất màu do chúng tôi đặt ra, P và Q, mỗi chất 1 mg/L.

1. Bạn muốn đo P trong một dung dịch chỉ có P. Bạn lấy bước sóng nào, và vì sao?
2. Bạn muốn đo P bên cạnh Q, chỉ với một lần đọc. Bây giờ là bước sóng nào?
3. Bạn muốn cả hai, với hai lần đọc. Hai bước sóng nào?
4. Một người bạn muốn đo Q ở 480 nm, "vì ở đó đường cong đi lên dốc như thế, nên nó nhạy". Bạn nói gì?
:::

::: figure fig:bee-check-light {fig=a1-10-check-choose-a-light width=1}
Dùng cho phần kiểm tra. P có đỉnh ở 520 nm và một đỉnh thứ hai, thấp hơn, ở 600 nm. Q có đỉnh ở 510 nm và không lấy gì sau 580 nm.
:::
