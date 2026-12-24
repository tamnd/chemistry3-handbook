---
title: Nguyên tử trên cái cân
source: content/A1-quantitative-analysis/09-precipitates-and-gravimetry/05-the-atom-on-the-balance.md
source_hash: 50e39b47
translator: agent:vi-2026-12
reviewed_by: ""
---

Cho đến giờ, bạn biết khối lượng của các nguyên tử, và cái cân kể cho bạn về mẫu. Hãy lật ngược lại. Bạn biết chính xác trong mẫu có gì. Bây giờ cái cân nói với bạn điều gì?

## Cái cân biết đếm {#sec:grv-counter}

Năm 1905, Richards và Wells hoà tan một mẩu bạc đã cân, thứ bạc tinh khiết nhất mà họ làm ra được, 7,24427 g. Họ đưa toàn bộ nó vào silver chloride, rửa, sấy khô, làm nóng chảy rồi cân lại. Chất rắn nặng 9,62508 g (@fig:grv-balance-counter).

::: figure fig:grv-balance-counter {fig=a1-09-balance-as-counter width=1}
Bạc đi vào và silver chloride đi ra. Mỗi nguyên tử bạc đã lấy một nguyên tử chlorine, nên tỉ số của hai khối lượng là tỉ số của hai nguyên tử.
:::

Bạc không hề nhiều thêm. Phần còn lại là chlorine, 2,38081 g. Và đây là ý nghĩ làm cho thí nghiệm này trở nên lớn lao: với mỗi nguyên tử bạc có *một* nguyên tử chlorine. Không ai biết có bao nhiêu nguyên tử, và cũng không ai cần biết. Số ấy ở hai phía như nhau, nên nó tự mất đi. Vậy
$$ \frac{m(\ce{AgCl})}{m(\ce{Ag})} = \frac{M(\ce{Ag}) + M(\ce{Cl})}{M(\ce{Ag})} = 1 + \frac{M(\ce{Cl})}{M(\ce{Ag})} . $$ {#eq:grv-ratio}
Một cái cân trên bàn so một nguyên tử chlorine với một nguyên tử bạc.

Họ làm mười lần, theo hai cách khác nhau. Trong bảy lần, chất rắn được hứng vào một chén lọc. Trong ba lần, nó không hề rời cái đĩa nơi nó được làm ra, nên trên đường đi không thể mất gì. Từ 100 g bạc, tính trung bình, có 132,8667 g silver chloride (@fig:grv-richards).

::: figure fig:grv-richards {fig=a1-09-richards-ratios width=1}
Mười lần làm của năm 1905 [@richards1905, page 65]. Cả trục chỉ rộng 0,012 g, đặt trên 132,86. Hai cách khớp nhau.
:::

Độ phân tán của mười lần là 0,0024 g trong 132,87 g. Đó là hai phần trong một trăm nghìn. Ở @lab:grv-silver-of-1905 bạn sẽ tự tính với những con số này.

::: example ex:grv-chlorine (Nguyên tử chlorine từ hai lần cân)
Trung bình của mười lần là 1,328667 g chloride cho 1 g bạc. Ngày nay bạc có khối lượng mol 107,8682 g/mol. Chlorine có bao nhiêu?

Với @eq:grv-ratio
$$ M(\ce{Cl}) = \qty{0.328667}{} \times \qty{107.8682}{g/mol} = \qty{35.4527}{g/mol} . $$
Độ không đảm bảo đo chuẩn của trung bình mười lần là $0{,}0024/\sqrt{10} = 0{,}0008$ g trong tỉ số cho 100 g bạc. Với chlorine, đó là $0{,}000008 \times 107{,}87 = 0{,}0008$ g/mol.

*Nhìn lại.* Bảng ngày nay ghi 35,45, và một cái cân của năm 1905 cũng nói như vậy.
:::

## Nhất quán mà sai {#sec:grv-stas}

Trước Richards đã có Stas, và năm 1905 người ta gọi công trình của ông là kinh điển. Ông được 132,848 g chloride từ 100 g bạc. Các lần làm của ông nằm sát nhau, tất cả trong vòng 0,006 phần trăm [@richards1905, page 6]. Tất cả đều quá thấp.

::: figure fig:grv-atomic-mass {fig=a1-09-atomic-mass-in-time width=1}
Khối lượng mol của bạc trong các bảng. Các vạch là độ không đảm bảo đo mà các bảng đưa ra, và sau năm 1961 chúng nhỏ hơn các điểm. Năm 1905 không có vạch, vì cuốn sách chỉ nói giá trị nào đang được dùng.
:::

Chỗ chênh lệch thì nhỏ, 0,019 trong 132,85. Nhưng nó rộng hơn hai lần toàn bộ độ phân tán của ông. Richards và Wells có một ý về việc nó từ đâu mà ra. Nếu trong bạc của ông có 0,015 phần trăm một thứ khác thì các con số khớp nhau. Họ không chứng minh được điều đó.

Trong một thí nghiệm khác, họ bắt được một lỗi ngay lúc nó xảy ra. Stas đã thả muối *rắn* vào dung dịch bạc của mình. Họ làm y như thế, và chất kết tủa khép lại quanh một ít muối rồi giữ nó. Sau hai giờ lắc và một ngày để yên, 0,014 phần trăm số muối vẫn còn thiếu, và phải mất bảy ngày mới lấy nó ra được. Vì sao Stas không nhận thấy? Các kết quả của ông nhất quán "simply because he used exactly the same method in each analysis" [@richards1905, page 34], nghĩa là chỉ vì lần phân tích nào ông cũng dùng đúng một phương pháp. Cùng một phương pháp thì gây ra cùng một lỗi.

Bạn đã gặp điều này ở Chương 3 của tập này. Làm lại nhiều lần thì cho thấy độ phân tán. Nó không bao giờ cho thấy độ chệch về một phía. Cái cho thấy độ chệch là một *cách thứ hai*, và vì thế ba lần làm trong cái đĩa đáng giá hơn ba lần nữa với cái lọc.

Và Richards và Wells cũng biết giới hạn của chính mình. Họ tính một "probable error" (sai số có thể) là 0,0005, và viết ngay tại chỗ ấy rằng nó không cho biết gì về các sai số không đổi. Họ cẩn thận như vậy là đúng. *Tỉ số* của họ đã sống cho đến ngày nay. Nhưng một tỉ số chỉ là một bậc của cái thang. Muốn có chính chlorine thì phải có người biết bạc. Năm 1905, các bảng ghi 107,930 cho bạc. Hai tác giả nghĩ rằng 107,920 gần sự thật hơn, và với nó họ viết 35,470 cho chlorine. Bạc của ngày nay nhẹ hơn (@fig:grv-atomic-mass), và cũng tỉ số ấy cho 35,453. Thang đo đã dời đi, còn phép đo thì ở lại.

Năm 1961, giá trị của chlorine trong bảng quốc tế là 35,453. Nó đứng trên bạc, và trên những tỉ số như thế này từ nhiều bàn tay [@ciaaw2026]. Ngày nay, một máy đo phổ khối lượng đếm các đồng vị, và nó đã tìm ra một điều mà cái cân không thể nói: chlorine không phải ở đâu cũng như nhau. Vì vậy bảng ngày nay ghi 35,45 và bỏ chữ số cuối đi.

## Không cần đường chuẩn {#sec:grv-no-line}

Hãy so hai chuỗi (@fig:grv-no-line). Một máy đo ánh sáng cho một con số không có nghĩa. Trước khi nó nói được điều gì về một mẫu, phải có người pha năm dung dịch có nồng độ đã biết rồi kẻ một đường qua chúng. Mỗi dung dịch ấy được pha bằng một cái cân và một bình định mức.

Phân tích khối lượng không cần gì trong số đó. Khối lượng trên đĩa cân đi qua @eq:grv-mass, còn hệ số thì đến từ công thức và bảng các nguyên tử. Chỉ có cái cân cần một vật chuẩn, và đó là một miếng kim loại. Một phương pháp tự đứng trên đôi chân mình như thế gọi là [phương pháp gốc]{.idx}. Các phương pháp khác cần một thứ để đứng lên, và thứ ấy thường là một trong những phương pháp này.

::: figure fig:grv-no-line {fig=a1-09-no-calibration-line width=1}
Hai chuỗi đi đến một nồng độ. Chuỗi trên đứng trên các dung dịch đã biết, và phải có người pha chúng. Chuỗi dưới đứng trên một cái cân và một công thức.
:::

Vậy khi nào phương pháp cổ nhất là phương pháp tốt nhất? Câu trả lời có ba phần.

*Nó tốt nhất* khi có nhiều điều phụ thuộc vào một con số, có đủ chất phân tích, và không ai vội. Những con số như thế là hàm lượng của một mẫu chuẩn, hay phép thử cho một phương pháp mới. Một phòng thí nghiệm tốt đạt đến một phần nghìn [@harveyac21grav, Section 8.2].

*Nó là một lựa chọn tồi* cho lượng vết, vì không có gì để cân. Nó là một lựa chọn tồi cho một trăm mẫu mỗi ngày, và cho một hỗn hợp mà trong đó vài thứ cùng rơi xuống với một bạn cặp.

*Và người ta không chọn nó vì nó lâu đời.* Ngày nay không ai cân barium sulfate vì lòng kính trọng. Một nhà hoá học cân nó khi nó trả lời được câu hỏi của Chương 1: kết quả phải tốt đến mức nào, và ai cần nó?

::: check chk:grv-ratio-to-mass
@fig:grv-check-ratio có một đường thẳng. Nó cho khối lượng mol của chlorine ứng với mỗi tỉ số của silver chloride và bạc, tính với bạc của ngày nay.

1. Hãy đọc giá trị ứng với tỉ số 132,850 g từ 100 g.
2. Một người làm mất 0,1 phần trăm chất rắn trên cái lọc mà không nhận thấy. Tỉ số thật là 132,867. Người ấy tìm được giá trị nào của chlorine?
3. Sai số bằng bao nhiêu phần trăm của chlorine? Vì sao nó lớn hơn 0,1 phần trăm?
:::

::: figure fig:grv-check-ratio {fig=a1-09-check-ratio-to-mass width=1}
Dùng cho phần kiểm tra. Khối lượng mol của chlorine theo khối lượng silver chloride từ 100 g bạc.
:::
