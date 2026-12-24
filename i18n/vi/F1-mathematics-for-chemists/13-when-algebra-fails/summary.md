---
title: Tóm tắt
source: content/F1-mathematics-for-chemists/13-when-algebra-fails/summary.md
source_hash: a286396f
translator: agent:vi-2026-12
reviewed_by: ""
---

Nước chanh có pH không, khi không công thức nào cho ra được nó? Có, và bạn đã tìm ra bằng bút chì, nhờ hỏi mười lần xem giá trị đoán quá cao hay quá thấp. @fig:num-chapter-map đặt bốn cách của chương này lên một trang.

::: figure fig:num-chapter-map {fig=f1-13-chapter-map width=1}
Bốn cách đi đến đáp số mà không có công thức. Hai cách đầu tìm một con số, hai cách sau đi theo một đường cong.
:::

- *Nghiệm không cần công thức.* Một phương trình có thể có một đáp số biết được đến bao nhiêu chữ số tuỳ ý, mà không có công thức nào cho nó.
- *Trước hết hãy hỏi có mấy nghiệm.* Nếu một vế chỉ tăng và vế kia chỉ giảm thì có nhiều nhất một nghiệm. Nếu dấu thay đổi mà đường cong không nhảy vọt thì có ít nhất một nghiệm.
- *Cân bằng điện tích.* Trong dung dịch nào thì điện tích dương cũng phải bằng điện tích âm. Chỉ một dòng ấy cho phương trình của pH, với bất kì hỗn hợp acid và muối nào.
- *Chia đôi.* Mỗi lần đoán cắt khoảng làm hai. Một chữ số cần ba đến bốn lần đoán. Với nồng độ, hãy chia đôi pH chứ đừng chia đôi nồng độ.
- *Tiếp tuyến.* Độ cao chia cho độ dốc cho biết phải nhảy bao xa. Ở gần nghiệm, mỗi bước nhảy làm số chữ số đúng tăng gấp đôi. Ở xa nghiệm, bước nhảy có thể dẫn đến một nghiệm sai, hoặc chẳng đến đâu.
- *Bước tiến.* Độ dốc lúc này nhân với một quãng thời gian ngắn cho giá trị tiếp theo. Nửa bước cho nửa sai số với Euler, một phần tư với Heun và một phần mười sáu với phương pháp bốn độ dốc.
- *Hai lần tính.* Phép tính nào cũng làm hai lần, lần thứ hai với nửa bước. Chỗ khác nhau cho thấy sai số lớn cỡ nào.
- *Phương trình cứng.* Quá trình nhanh nhất quyết định bước tiến dài nhất, ngay cả khi nó đã xong từ lâu.
- *Bước lùi.* Bước lùi lấy độ dốc ở cuối bước. Nó không bao giờ nổ tung, và mỗi bước lùi đòi bạn tìm nghiệm của một phương trình.
- *Bốn phép thử.* Lấy nửa bước, canh chừng điều phải giữ nguyên, tính một trường hợp đã biết đáp số, và làm lại theo cách thứ hai.

## Các công thức và giới hạn của chúng

| Công thức | Số | Nó đúng khi |
| ------------------------ | ------------ | ------------------------------ |
| điện tích của một acid trong nước | @eq:num-acetic | acid có một proton và không có gì khác mang điện |
| điện tích của nước chanh | @eq:num-lemon | bỏ qua mọi ion khác của nước chanh, như ion potassium |
| điện tích trung bình $z$ | @eq:num-mean-charge | acid có ba proton, và các hằng số hợp với nước ấy |
| độ rộng sau $n$ lần đoán | @eq:num-width | lúc đầu nghiệm nằm bên trong |
| giá trị đoán tiếp theo của Newton | @eq:num-newton | phép tính thì lúc nào cũng làm được; nó có ích ở gần nghiệm, nơi độ dốc khác không |
| $e_\mathrm{new}$ từ $e^2$ | @eq:num-double | phương trình bậc hai của acid, xuất phát trên không |
| bước tiến của Euler | @eq:num-euler | bước ngắn so với thời gian để độ dốc thay đổi |
| bước của Heun | @eq:num-heun | phần mất đi tỉ lệ với $y$, và bước ngắn |
| bước dài nhất $\Delta t < 2/k$ | @eq:num-stable | bước tiến, và phần mất đi tỉ lệ với $y$ |
| bước lùi | @eq:num-backward-factor | phần mất đi tỉ lệ với $y$; êm với mọi bước, nhưng chỉ đúng với bước ngắn |

Các cân bằng điện tích là hoá học. Chúng tốt đến đâu là nhờ danh sách các ion và nhờ các hằng số. Các hàng khác là toán học, và phần lớn chỉ được chỉ ra cho một kiểu phương trình. Với những tốc độ khác, lời nói vẫn thế còn con số thì khác, và lần tính thứ hai với nửa bước là để tìm ra điều đó.

## Các kí hiệu

| Kí hiệu | Ý nghĩa và đơn vị | Ở đâu |
| ------------ | -------------------------------------------- | ------------ |
| $h$ | $[\ce{H3O+}]$ tính bằng mol/L, viết như một con số thuần | @sec:too-high-or-too-low |
| $K_1, K_2, K_3$ | ba hằng số acid của citric acid | @sec:too-high-or-too-low |
| $z$ | số điện tích âm trung bình trên một phân tử acid | @sec:too-high-or-too-low |
| $F(x)$ | biểu thức phải trở thành không | @sec:follow-the-tangent |
| $e$ | sai số của một giá trị đoán, theo đơn vị của $x$ | @sec:follow-the-tangent |
| $\Delta t$ | độ dài của một bước, đơn vị thời gian | @sec:step-through-time |
| $k$ | hằng số tốc độ, một chia cho đơn vị thời gian | @sec:step-through-time |
| $k\,\Delta t$ | phần mà một bước tiến lấy đi | @sec:fast-and-slow |

## Sáu câu hỏi cho ngày mai

Hãy gấp sách lại mà trả lời, một ngày sau hôm nay. Nếu câu nào không nhớ ra, hãy đến mục ghi trong ngoặc.

1. Làm sao bạn biết một acid yếu chỉ có một pH? (@sec:too-high-or-too-low)
2. Vì sao đường cong của nước chanh không có bậc nào sau proton thứ nhất? (@sec:too-high-or-too-low)
3. Tiếp tuyến làm được gì tốt hơn cách chia đôi, và với nó điều gì có thể hỏng? (@sec:follow-the-tangent)
4. Bạn đã chạy một chương trình một lần. Bạn làm gì để biết con số của nó tốt đến đâu? (@sec:step-through-time)
5. Phương trình cứng là gì, và vì sao chỉ đi bước ngắn lúc đầu thì không ích gì? (@sec:fast-and-slow)
6. Hãy kể bốn phép thử. Phép nào trong số đó tìm ra một hằng số sai? (@sec:can-you-trust-it)
