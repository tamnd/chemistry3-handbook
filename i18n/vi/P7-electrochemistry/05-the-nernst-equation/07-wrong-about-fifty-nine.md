---
title: Những ý nghĩ sai về định luật Nernst
source: content/P7-electrochemistry/05-the-nernst-equation/07-wrong-about-fifty-nine.md
source_hash: 2db11633
translator: agent:vi-2026-12
reviewed_by: ""
---

Các giáo viên tương lai đã gặp khó khăn với thế của một nửa pin và của cả pin, và với cân bằng trong pin. Một nghiên cứu năm 2002 cho biết như vậy [@ozkaya2002]. Chúng tôi chỉ đọc phần tóm tắt của nó, nên không biết có bao nhiêu người. Ba cái bẫy dưới đây cùng thuộc vùng ấy. Chúng tôi không tìm thấy số đếm nào cho chúng.

## Nhân đôi phương trình {#sec:nst-double-the-equation}

::: misconception mis:nst-double-the-equation (Viết phương trình gấp đôi thì điện áp khác đi)
*"Tôi viết $\ce{2Ag+ + 2e- -> 2Ag}$. Bây giờ $z$ là 2, vậy bạc có 30 mV cho mỗi hệ số mười."* Khi ấy hoạt độ cũng được bình phương, và $\frac{1}{2}\ln a^2 = \ln a$. Điện áp không để ý bạn viết ra bao nhiêu phản ứng (@sec:nst-one-or-two).
:::

::: figure fig:nst-wrong-double-the-equation {fig=p7-05-wrong-double-the-equation width=1}
Bên trái, sai: số 2 chỉ đi vào $z$ mà không đi vào chỗ nào khác. Bên phải: nó đi vào cả hai chỗ, và triệt tiêu. Ở dưới: cái gì mới thật sự quyết định độ dốc.
:::

Chỗ nhầm này có một nguồn gốc tử tế. Với đồng, $z$ là 2, và ở đó độ dốc là 30 mV. Nhưng ở đó số 2 thuộc về *một* ion mang hai điện tích. Bạn thấy chỗ khác nhau ở đồng hồ chứ không ở phương trình: hãy pha loãng mười lần rồi nhìn.

## Pha loãng làm đổi thế chuẩn {#sec:nst-standard-stays}

::: misconception mis:nst-standard-stays (Pha loãng dung dịch thì $E^\circ$ có giá trị khác)
*"Trong acid loãng, $E^\circ$ lớn hơn."* *Điện áp* thì lớn hơn. $E^\circ$ thuộc về các hoạt độ bằng một, và nó vẫn là nó (@sec:nst-line-to-zero). Nó thay đổi theo nhiệt độ, theo đơn vị của áp suất, và khi bạn chọn một nửa phản ứng khác.
:::

Có một điều làm cái bẫy này sâu. Thế điều kiện thì *có* thay đổi theo dung dịch (@sec:nst-standard-or-formal). Hai cái tên gần giống nhau có hai bản chất. Khi thấy một thế có kí hiệu nhỏ ở trên, bạn hãy hỏi đó là thế nào, và trong chất lỏng nào.

## Định luật cho biết điện áp của pin {#sec:nst-battery-in-use}

::: misconception mis:nst-battery-in-use (Định luật Nernst cho điện áp của viên pin trong đèn)
*"Kẽm của nó đã dùng hết một nửa, vậy tôi tính được đèn nhận bao nhiêu vôn."* Định luật là cho lúc nghỉ. Khi đèn sáng, ranh giới cần vài phần vôn để chạy nhanh, và nước cần vài phần để đẩy các ion đi. Định luật cho số lớn nhất mà pin có thể có (@sec:nst-not-only-metals).
:::

Với cái pin acid của chương này thì chẳng ai phiền, vì đồng hồ của nó gần như không lấy dòng điện nào. Ở một viên pin đang làm việc, phần mất đi có thể lớn hơn tất cả các hệ số mười của chương này cộng lại. Lớn bao nhiêu là câu hỏi của Chương 7.

## Ba cái bẫy nhỏ hơn {#sec:nst-smaller-traps}

"Hệ số là 59 mV." Ở 25 °C thì đúng. Một điện cực pH trong nước 80 °C có 70 mV, và một máy đo không biết điều này sẽ chỉ sai pH.

"$\ln$ hay $\lg$ thì cũng thế." Khác nhau 2,3 lần đấy. Số 25,7 đi với $\ln$, và số 59,2 đi với $\lg$. Nếu điện áp của bạn sai 2,3 lần, bạn biết phải tìm ở đâu.

"Nồng độ bằng 0 cho điện áp vô tận." Trên giấy thì đúng. Trong một cái cốc thật, lúc nào cũng có một ít ion ấy, từ chính kim loại hoặc từ vết bẩn. Hoặc một nửa phản ứng khác giành lấy chỗ. Một cái đồng hồ chạy đến một con số lạ đang nói rằng không ai giữ điện cực cả.
