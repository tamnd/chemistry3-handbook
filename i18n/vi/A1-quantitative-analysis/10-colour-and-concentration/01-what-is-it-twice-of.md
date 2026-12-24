---
title: Nó là gấp đôi của cái gì?
source: content/A1-quantitative-analysis/10-colour-and-concentration/01-what-is-it-twice-of.md
source_hash: 802b5e6a
translator: agent:vi-2026-12
reviewed_by: ""
---

Hãy cắt khối trà thành những lát mỏng, như cắt một ổ bánh mì, và cho ánh sáng đi qua chúng từ dưới lên. Mỗi lát có cùng một số phân tử trà ở trong. Mỗi lát làm gì?

## Chia phần, không phải trừ đi {#sec:bee-share}

Một lát không thể biết bao nhiêu ánh sáng đã lên đường. Nó nhận những gì lát trước để lại, và nó lấy cùng một *phần* của chừng ấy. Nếu lát đầu tiên lấy một nửa ánh sáng thì trong 100 phần còn lại 50. Lát thứ hai lấy một nửa của 50 phần này. Nó không lấy nốt 50 phần kia. Vậy còn lại 25 phần, rồi 12,5, và cứ thế (@fig:bee-shared).

::: figure fig:bee-shared {fig=a1-10-light-is-shared-not-subtracted width=1}
Sáu lát bằng nhau, và mỗi lát cho một nửa ánh sáng đi qua. Phía trên: ánh sáng còn lại. Mỗi lần nó giảm một nửa và không bao giờ về đến 0. Phía dưới: độ hấp thụ. Mỗi lần nó tăng cùng một bước, 0,301.
:::

Đây là dự đoán thứ nhất: ba tấm lọc cho một phần tám đi qua, $\frac12 \cdot \frac12 \cdot \frac12$. "Không gì cả" là do trừ, và "một phần sáu" là do lấy một nửa chia cho ba.

Bây giờ đến dự đoán thứ hai. Hãy pha loãng chất lỏng xanh xuống một nửa. Việc này cũng như lấy đi một nửa số lát. Chúng ta tìm một phần mà dùng hai lần thì cho 50 phần trăm, và đó là $\sqrt{0{,}50} = 0{,}71$. Vậy 71 phần trăm đi qua. Nếu bạn chọn 75 thì bạn đã chia đôi phần ánh sáng *bị mất*, từ 50 xuống 25. Đó là lỗi tự nhiên nhất trong lĩnh vực này, và nó có một cái tên trong chương này: *nửa chất màu, nửa phần ánh sáng bị mất*. Ở đây nó chỉ sai 4 phần trong 100. Với một chất lỏng tối thì nó sai hoàn toàn.

::: figure fig:bee-slices {fig=a1-10-slices-slider interactive=slices-slider width=1}
Hãy thêm lát và nhìn hai con số. Ánh sáng còn lại giảm theo cùng một thừa số, và độ hấp thụ tăng theo cùng một bước. Trong bản in bạn thấy hai, bốn và tám lát, mỗi lát cho 80 phần trăm đi qua. Trong bản web bạn chọn số lát và phần mà một lát cho đi qua.
:::

Hãy di chuyển con trượt trong @fig:bee-slices, hoặc đi dọc theo ba bức hình. Ánh sáng đi xuống theo một đường cong ngày càng nằm ngang. Độ hấp thụ đi lên như cầu thang. Nếu bạn muốn *đếm* số lát thì hãy nhìn cầu thang.

## Hai cái tên cho một ánh sáng {#sec:bee-two-names}

Trong phòng thí nghiệm không ai đếm photon ở đèn rồi đếm ở cuối đường. Một cái máy đo ánh sáng đến được phía sau chất lỏng, và chia nó cho ánh sáng đến được phía sau cũng cái cuvette ấy khi trong đó chỉ có nước. Phần này có một cái tên.

::: definition def:bee-transmittance (Độ truyền qua) {lean="none: một tỉ số có tên, không có gì để chứng minh"}
Ánh sáng có công suất $P_0$ đi vào một chất lỏng, và ánh sáng có công suất $P$ đi ra. **Độ truyền qua** là phần đi qua được:
$$ T = \frac{P}{P_0} , \qquad A = -\log_{10} T . $$ {#eq:bee-transmittance}
Nó thường được cho bằng phần trăm.
:::

Nửa sau của @eq:bee-transmittance là độ hấp thụ mà bạn đã biết từ @def:sol-absorbance. Ở đó chúng ta viết $I$ cho ánh sáng. Trong tập này $I$ là lực ion của một dung dịch, nên ánh sáng nhận chữ $P$, cho công suất của nó.

$T$ và $A$ nói cùng một điều. Chúng là hai thang đo trên một cây thước, như @fig:bee-ruler cho thấy. Hãy nhìn đầu bên phải. Từ $A = 2$ đến $A = 3$, đối với một photon thì chất lỏng tối đi mười lần, còn trên thang của ánh sáng thì đó là 0,9 phần cuối cùng trong một trăm. Ở đó, một khác biệt lớn về lượng chất nằm trong một khác biệt tí hon về ánh sáng. Hãy nhớ điều này cho @sec:bee-valley.

::: figure fig:bee-ruler {fig=a1-10-ruler-of-darkness width=1}
Một cây thước với hai thang đo. Phía trên là độ hấp thụ, với những bước bằng nhau. Phía dưới là ánh sáng đi qua được. Mỗi bước 0,301 làm ánh sáng giảm một nửa, và mỗi bước 1 để lại một phần mười.
:::

::: example ex:bee-table (Đi dọc cây thước)
Ba chất lỏng có độ hấp thụ 0,3; 0,6 và 0,9. Chúng cho bao nhiêu ánh sáng đi qua?

Từ @eq:bee-transmittance, $T = 10^{-A}$. Với $A = 0{,}3$ thì đó là $10^{-0{,}3} = 0{,}501$, vậy 50 phần trăm. Với 0,6 thì đó là $10^{-0{,}6} = 0{,}251$, hay 25 phần trăm. Với 0,9 thì đó là 12,6 phần trăm. Mỗi bước 0,3 làm ánh sáng giảm một nửa, gần đúng đến chữ số cuối, và điều này đáng học thuộc lòng: *0,3 là một nửa.*

Theo chiều ngược lại: một chất lỏng cho 63 phần trăm đi qua. Khi đó $A = -\log_{10} 0{,}63 = 0{,}20$. Độ lớn này có hợp lí không? Nó phải nhỏ hơn 0,3, vì hơn một nửa đi qua được. Đúng vậy.
:::

Và đây là câu trả lời cho cái tựa. Khi bạn tăng gấp đôi lượng trà, bạn tăng gấp đôi *độ hấp thụ*. Màu mà bạn thấy đi theo ánh sáng, còn ánh sáng đi theo một luỹ thừa của mười.

## Định luật, và điều mới trong nó {#sec:bee-law}

Trong Tập P2 chúng ta có $A = \varepsilon c l$ từ hai giả định: mỗi phân tử tự làm việc một mình, và toàn bộ ánh sáng có cùng một màu. Một giả định có thể sai, và ở @sec:bee-broad và @sec:bee-bends chúng sẽ sai, lần lượt từng cái. Trước hết chúng ta phát biểu định luật dưới một dạng có thể đem ra thử. Nó mang tên hai người, và phần lớn các sách gọi nó là **định luật Beer-Lambert**.

::: law law:bee-beer-lambert (Định luật Beer và Lambert) {evidence=lab:bee-two-depths lean="none: một định luật thực nghiệm có giới hạn, và các giới hạn ấy là chủ đề của chương; phần toán của nó là der:sol-absorbance của Tập P2"}
Với ánh sáng một màu, độ hấp thụ của một dung dịch trong suốt tỉ lệ với nồng độ $c$ của chất hấp thụ và với chiều dài $l$ của quãng đường đi qua nó:
$$ A = \varepsilon c l . $$ {#eq:bee-beer-lambert}
Hệ số $\varepsilon$ thuộc về chất ấy, về dung môi và về màu của ánh sáng.
:::

Định luật nói gì về các phân tử? @fig:bee-three-views có cốc trà ba lần. Trong bức hình ở giữa, mỗi phân tử là một tấm bia nhỏ cho ánh sáng. Đối với một photon thì tấm bia đứng ở lát nào cũng thế. Điều đáng kể là có bao nhiêu tấm bia trên đường đi của nó, và $c \cdot l$ chính là con số ấy, chỉ sai một hằng số nhân. Trà gấp đôi nghĩa là số tấm bia gấp đôi.

::: figure fig:bee-three-views {fig=a1-10-three-views-tea width=1}
Trà trong ba cách nhìn: điều bạn thấy, điều một photon gặp, và điều nhà hoá học viết. Các phân tử bắt ánh sáng được vẽ quá to và quá sát nhau.
:::

Hệ số $\varepsilon$ có thể rất lớn. Tập này sẽ dùng đi dùng lại một chất màu vàng. Đó là tartrazine, phẩm màu thực phẩm có số E 102. Các quy định về độ tinh khiết của Liên minh châu Âu cho biết nó mạnh đến đâu với ánh sáng tím khoảng 426 nm. Một dung dịch có một gam trong 100 mL sẽ có độ hấp thụ 530 trong một cuvette 1 cm [@eudirective9545]. Không cái máy nào đọc được con số 530 này. Nếu bạn tin @fig:bee-ruler thì không một photon nào của ánh sáng ấy đi qua được. Con số được tính từ một dung dịch loãng, và nó chỉ là một cách viết ra một độ dốc. Với những đơn vị cho gian bếp,

$$ a = \frac{530}{\qty{10000}{} \text{ mg/L} \cdot 1 \text{ cm}} = \qty{0.053}{} \text{ L/(mg cm)} . $$ {#eq:bee-slope-of-yellow}

Vậy một miligam trong một lít có độ hấp thụ 0,053 trong một cuvette 1 cm. Một miligam chỉ bằng vài hạt đường, trong cả một lít nước. Ánh sáng mất 11 phần trong 100, và bạn sẽ thấy một màu vàng nhạt. Với khối lượng mol 534,37 g/mol, hệ số mol là $\varepsilon = 0{,}053 \cdot 534{,}37 \cdot 1000 = 28\,300$ L/(mol cm).

::: example ex:bee-from-epsilon (Trong chai có bao nhiêu chất vàng?)
Một thứ nước chanh màu vàng được pha loãng bằng nước, từ 5,00 mL thành 50,0 mL. Trong một cuvette 1,00 cm nó có độ hấp thụ 0,371 ở 426 nm. (Con số do chúng tôi đặt ra, và chúng ta giả sử màu vàng là của tartrazine.) Trong một lít nước chanh có bao nhiêu chất màu?

Trong dung dịch đã pha loãng, $c = A/(a l) = 0{,}371/(0{,}053 \cdot 1{,}00) = 7{,}0$ mg/L. Nước chanh có gấp mười lần chừng ấy, 70 mg/L.

Điều này có hợp lí không? Trong một cuvette 1 cm, chính nước chanh sẽ có $A = 3{,}7$, và cứ 5000 photon thì một photon đi qua. Vì thế nó đã được pha loãng.
:::

Một con số lấy từ bảng thì tốt cho cái nhìn đầu tiên, như ở đây. Nhưng cái bảng không biết máy của bạn. Với một kết quả mà có người sẽ dựa vào, bạn đo độ dốc của chính mình, bằng máy của mình và chất màu của mình. Đó là chủ đề của Chương 11.

## Hai chất màu trong một cốc {#sec:bee-two-dyes}

Hãy rót một phẩm màu vàng và một phẩm màu xanh lam vào nhau. Mỗi phân tử lấy ánh sáng của riêng nó và không quan tâm đến loại kia. Vậy một photon phải đi qua cả hai đám đông. Phần đi qua được là một tích, $T = T_1 T_2$, và logarit biến nó thành một tổng:

$$ A = A_1 + A_2 = (\varepsilon_1 c_1 + \varepsilon_2 c_2)\, l . $$ {#eq:bee-sum}

::: figure fig:bee-two-dyes {fig=a1-10-two-dyes-add width=1}
Một chất màu vàng, một chất màu xanh lam, và cả hai trong một cốc. Ở mỗi màu của ánh sáng, đường cong phía trên là tổng của hai đường phía dưới. Ở 630 nm chất màu vàng không lấy gì, nên ở đó bạn chỉ thấy chất xanh lam. Các độ cao là của quy định về độ tinh khiết, cho 8 mg/L chất vàng và 5 mg/L chất xanh lam [@eudirective9545]. Hình dạng của các dải thì được vẽ ra, không phải đo.
:::

*Độ hấp thụ thì cộng với nhau, ánh sáng thì không.* Nếu một chất màu cho 50 phần trăm đi qua và chất kia cho 40 phần trăm, thì cả hai cùng nhau cho 20 phần trăm đi qua, không phải 90 và không phải 45. Tính bằng độ hấp thụ thì đó là $0{,}301 + 0{,}398 = 0{,}699$.

Thuỷ tinh, nước và màu nâu của một thứ nước dùng cũng góp độ hấp thụ của mình vào. Đây là tin tốt, vì cái gì đã cộng vào thì có thể trừ ra (@sec:bee-blank). Và đây cũng là tin xấu: ở một màu của ánh sáng bạn chỉ có một tổng duy nhất, và từ đó không cái máy nào thấy được có bao nhiêu thứ ở trong. Hai chất màu chưa biết cần hai phép đo, ở hai màu mà chúng cư xử khác nhau. @exr:bee-two-dyes làm việc này với một cặp có thật.

::: check chk:bee-fill-the-table
1. @fig:bee-check-table có năm chỗ trống. Hãy điền vào mà không dùng máy tính. Bạn chỉ cần "0,3 là một nửa" và "1 là một phần mười".
2. Một chất lỏng cho 10 phần trăm ánh sáng đi qua. Bạn pha loãng nó xuống một phần mười nồng độ cũ. Bây giờ nó cho bao nhiêu đi qua: 1, 19, 79 hay 100 phần trăm?
3. Một người bạn nói: "Độ hấp thụ bằng 0, vậy là không có ánh sáng." Nói thế nào mới đúng?
:::

::: figure fig:bee-check-table {fig=a1-10-check-fill-the-table width=1}
Dùng cho phần kiểm tra. Mỗi hàng là một chất lỏng.
:::
