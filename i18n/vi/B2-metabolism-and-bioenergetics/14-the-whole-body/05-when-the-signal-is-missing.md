---
title: Khi thiếu tín hiệu
source: content/B2-metabolism-and-bioenergetics/14-the-whole-body/05-when-the-signal-is-missing.md
source_hash: 708724b9
translator: agent:vi-2026-12
reviewed_by: ""
---

Một ngày của người làm ví dụ phụ thuộc vào một lời nhắn. Khi lời nhắn không đến thì tấm bản đồ trông ra sao? Trong bệnh *tiểu đường* loại 1 (cũng gọi là đái tháo đường), cơ thể không làm ra insulin, hoặc gần như không. Ta nhìn nó như những nhà hoá học. Mọi chuyện khác là việc của bác sĩ.

## Một cái cổng đóng, ba thứ tăng lên {#sec:bdy-three-rise}

Hãy đi qua @def:bdy-insulin-action và lật ngược từng phần.

- *Các cửa ở lại bên trong.* Cơ và mỡ lấy vào ít glucose, dù máu đầy glucose. Glucose tăng.
- *Gan không nghe thấy rằng các kho phải đầy lên.* Nó cứ cắt glycogen và cứ xây glucose. Nó rót thêm vào một cái bồn đã đầy.
- *Mô mỡ thả ra mà không có phanh.* Acid béo tăng.
- *Gan đốt những gì đi đến và không đốt hết được.* Nó làm ra thể ketone, nhiều hơn mức cơ và não dùng hết. Chúng cũng tăng.

::: figure fig:bdy-signal-missing {fig=b2-14-signal-missing-map width=1}
Tấm bản đồ khi thiếu insulin. Một cái cổng đóng lại, và ba phân tử tăng lên. Đây là một căn bệnh, và cần có bác sĩ.
:::

Đó là một bức tranh lạ. Cơ thể có tấm bản đồ của một cơn đói dài, mà cùng lúc ấy máu của nó lại đầy đường. Người ta từ lâu đã gọi đó là *đói giữa cảnh thừa mứa*. Không con phố nào hỏng. Mọi enzyme đều có mặt. Chỉ thiếu lời nhắn nói rằng: đã có một bữa ăn.

Hãy so với một đêm bình thường. Khi ấy insulin thấp chứ không vắng hẳn. Một chút thôi cũng đủ giữ chất béo lại, nên dòng thể ketone vẫn nhỏ. Không có insulin thì cái vòi khoá ấy không còn (@sec:ket-health).

## Vì sao máu trở nên chua {#sec:bdy-sour}

Mỗi acetoacetate và mỗi 3-hydroxybutyrate được làm ra cùng một H⁺ (@eq:ket-make). Khi chúng bị đốt, H⁺ ấy lại được dùng hết. Khi chúng dồn lại, H⁺ ở lại. Nó gặp hệ đệm của máu:

$$ \ce{H+ + HCO3- -> CO2 + H2O}. $$

::: example ex:bdy-buffer (Năm milimol acid)
Máu làm ví dụ có 24 mmol/L $\ce{HCO3-}$ và 1,2 mmol/L $\ce{CO2}$ hoà tan, và pH của nó là 7,40 (@sec:wat-blood-numbers). Bây giờ có 5 mmol/L acid mới đi vào. pH là bao nhiêu nếu phổi mang phần $\ce{CO2}$ mới đi? Trong một cái chai đóng kín thì nó là bao nhiêu?

*Lời giải.* Acid dùng hết một phần $\ce{HCO3-}$: $24 - 5 = 19$ mmol/L.

Có phổi thì $\ce{CO2}$ vẫn ở 1,2:
$$ \mathrm{pH} = \qty{6.1}{} + \log\frac{19}{\qty{1.2}{}} = \qty{7.30}{}. $$

Trong cái chai đóng kín, $\ce{CO2}$ tăng đến $1{,}2 + 5 = 6{,}2$ mmol/L:
$$ \mathrm{pH} = \qty{6.1}{} + \log\frac{19}{\qty{6.2}{}} = \qty{6.59}{}. $$

*Kiểm tra.* Tỉ số giảm từ 20 xuống 15,8 khi có phổi, và xuống 3,1 khi không có. Phổi làm phần lớn công việc, như trong @sec:buf-two-doors. Nhưng phổi không mang lại được phần $\ce{HCO3-}$ đã mất. Đây là một phép tính về một hệ đệm, không phải cách đọc một kết quả thử máu.
:::

::: figure fig:bdy-acid {fig=b2-14-acid-in-the-buffer width=1}
pH của máu làm ví dụ theo lượng acid đi vào. Đường cong trên: phổi giữ $\ce{CO2}$ hoà tan ở 1,2 mmol/L. Đường cong dưới: một cái chai đóng kín. Tính với các con số của @ex:bdy-buffer.
:::

Hãy nhìn hình dạng của đường cong trên trong @fig:bdy-acid. Lúc đầu nó xuống chậm, rồi càng lúc càng nhanh. Khi $\ce{HCO3-}$ đã dùng hết thì không còn gì giữ pH lại nữa.

Tên của trạng thái này là *nhiễm toan ketone do tiểu đường* (diabetic ketoacidosis). Nó đe doạ tính mạng, và phải được điều trị ngay trong bệnh viện [@nhsketoacidosis2026]. Các dấu hiệu là khát dữ dội, nôn, thở sâu, hơi thở có mùi trái cây, và người bệnh trở nên buồn ngủ hoặc lú lẫn. **Ai thấy những dấu hiệu này ở một người thì gọi ngay số cấp cứu** (ở Việt Nam là 115, và nếu không gọi được thì gọi 113), kể cả khi không ai biết người ấy có bị tiểu đường hay không. Mùi ấy là của acetone, thể ketone thứ ba. Trang này không đưa ra con số nào để so sánh, và không ai tự đoán bệnh cho mình bằng một cuốn sách được.

## Lời nhắn trong một cái lọ {#sec:bdy-1922}

Cho đến năm 1922, chưa ai trả lại được lời nhắn ấy. Ngày 11 tháng 1 năm đó, cậu bé 14 tuổi Leonard Thompson đang hấp hối trong một bệnh viện ở Toronto và nhận mũi tiêm insulin đầu tiên. Chất chiết chưa đủ tinh khiết, và cơ thể cậu phản ứng xấu. James Collip làm việc với nó mười hai ngày. Mũi tiêm thứ hai, ngày 23 tháng 1, đã có tác dụng [@wikipediainsulin2026]. Từ đó, insulin dùng làm thuốc đã cứu mạng rất nhiều người, và liều dùng là việc của bác sĩ.

Vì sao phải tiêm? Insulin là một protein. Trong ruột, nó sẽ bị cắt thành amino acid như protein của một hạt đậu.

Ở dạng bệnh hay gặp hơn, loại 2, insulin vẫn có, nhưng các tế bào đáp lại nó yếu, và về sau cơ thể làm ra ít hơn. Cũng tấm bản đồ ấy giúp bạn suy nghĩ về nó. Điều trị nó thế nào là việc của y học, không phải của cuốn sách này.

## Bốn giờ trên một tấm bản đồ {#sec:bdy-four-hours}

::: figure fig:bdy-four-hours {fig=b2-14-four-hours-one-map interactive=four-hours-one-map width=1}
Một tấm bản đồ ở bốn thời điểm: sau bữa ăn, lúc chạy, buổi sáng, và khi không có insulin. Các con phố lần nào cũng như nhau. Chỉ các cổng khác nhau. Mũi tên rộng là con phố rộng, vẽ bằng mắt chứ không đo.
:::

Cả cuốn sách được viết ra để đi đến bức tranh này. Hãy lấy ngón tay đi qua nó, hết thời điểm này đến thời điểm kia. Với mỗi thời điểm, hãy hỏi ba điều. Carbon đến từ đâu? Electron đi đâu? Ai trả bằng ATP?

Bạn đã bắt đầu với một gói thức ăn trên bàn, và bạn đã hỏi các kilôjun của nó đi đâu. Bây giờ bạn theo được chúng: vào các kho, qua các khay và chuỗi hô hấp, qua bức tường của ti thể, vào đồng tiền, và cuối cùng thành hơi ấm. Vài trăm phản ứng làm việc đó, và không phản ứng nào biết kế hoạch chung. Mỗi phân tử phản ứng với cái mà nó gặp. Tất cả những điều ấy gộp lại thành một con người thức dậy vào buổi sáng và nhớ tên mình. Hoá học mô tả được chuyện này từng bước một, và nó vẫn là một điều kì diệu.
