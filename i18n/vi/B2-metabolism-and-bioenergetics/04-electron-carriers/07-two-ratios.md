---
title: Hai tỉ số trong một bảng
source: content/B2-metabolism-and-bioenergetics/04-electron-carriers/07-two-ratios.md
source_hash: 9bc80453
translator: agent:vi-2026-12
reviewed_by: ""
---

Trong một bảng thế có hai dòng khác mọi dòng còn lại. Chúng cho thêm một giá trị thứ hai, "trong tế bào", và bên cạnh đó là một tỉ số. Hai con số cho một điều! Một chỗ như thế trong bảng là một món quà, vì bạn thử được xem bảng có khớp với chính nó không.

::: lab lab:nad-two-ratios (Hai tỉ số) {kind=data data=half-reactions}

Chúng tôi chép các dòng này từ một bảng trên Wikipedia [@wikipediahalfreactions2026].

| Chất mang | $E^{\circ\prime}$ | $E$ trong tế bào | Tỉ số trong bảng |
| ------------ | ------------ | ------------ | ------------------------ |
| NAD⁺/NADH | −0,320 V | −0,280 V | 30 rỗng cho mỗi khay đầy |
| NADP⁺/NADPH | −0,320 V | −0,370 V | 50 đầy cho mỗi khay rỗng |

1. *Đoán.* Chất mang nào đã đi lên trên thang, về phía các nhiên liệu, và chất nào đã đi xuống? Vì sao chúng đi ngược chiều nhau?
2. *Từng bước mười lần.* Tỉ số 30 là $10^{1{,}48}$, và tỉ số 50 là $10^{1{,}70}$. Hãy chia mỗi độ dời cho số mũ của nó. Bạn được bao nhiêu milivôn cho mỗi hệ số mười?
3. *Định luật.* Tính cũng con số ấy từ @eq:nad-real-potential, ở 25 °C và ở 37 °C.
4. *Đi ngược.* Tỉ số nào ứng với −0,280 V, và tỉ số nào ứng với −0,370 V? Hãy tính cho cả hai nhiệt độ. Dòng nào trong hai dòng khớp với chính nó?
5. *Ai làm đầy được ai?* Một bước được leo nhiều nhất 10 kJ/mol. Lactate (−0,19 V), malate (−0,17 V) hay succinate (+0,03 V) có làm đầy được một NAD⁺ đứng ở −0,280 V không? Còn một NAD⁺ của bào tương, ở −0,228 V?
6. *Còn thiếu gì?* Bảng cho một con số cho "một tế bào". Đó là tế bào nào? Bạn muốn biết thêm điều gì?

:::

## So sánh {#sec:nad-ratios-compare}

**Điều bạn đoán.** NAD⁺ phần lớn rỗng, nên nó sẵn lòng nhận. Trong hình của chúng ta, nó đi *xuống*, ra xa các nhiên liệu, đến −0,280 V. NADPH phần lớn đầy và nó đẩy. Nó đi lên.

**Từng bước mười lần.** Dòng thứ nhất cho $40/1{,}48 = 27$ mV và dòng thứ hai cho $50/1{,}70 = 29$ mV. Hai số gần nhau, nhưng không bằng nhau.

**Định luật.** $2{,}303\,RT/2F$ là 29,6 mV ở 25 °C và 30,8 mV ở 37 °C.

**Đi ngược.** Ở 25 °C, −0,370 V ứng với 49 khay đầy cho mỗi khay rỗng. Bảng ghi 50, vậy dòng này khớp với chính nó, và nó đã được tính cho 25 °C. Ở 37 °C thì sẽ là 42. Dòng kia không khớp bằng. Với −0,280 V thì cần 23 khay rỗng cho mỗi khay đầy ở 25 °C, và 20 ở 37 °C. Tỉ số 30 sẽ cho −0,276 V ở 25 °C. Có người đã làm tròn, hoặc hai con số đến từ hai nguồn. Chúng tôi không biết là trường hợp nào.

Đó có phải là một lỗi không? Chỉ là 4 mV, hay 0,8 kJ/mol. Dù sao bạn cũng học được một điều về bảng: chữ số thứ hai sau dấu phẩy thì chắc, còn chữ số thứ ba thì không.

**Ai làm đầy được ai?** Mười kilôjun với hai electron là 0,052 V.

| Nhiên liệu | Sang NAD⁺ ở −0,280 V | Sang NAD⁺ ở −0,228 V |
| ------------ | ------------------------ | ------------------------ |
| lactate | +17,4 kJ/mol, không | +7,3 kJ/mol, có |
| malate | +21,2 kJ/mol, không | +11,2 kJ/mol, suýt được |
| succinate | +59,8 kJ/mol, không | +49,8 kJ/mol, không |

Trong bào tương, lactate làm đầy được cái khay, và malate thì gần được. "Gần được" không phải là một bức tường. Nếu sản phẩm bị lấy đi, malate cũng làm được (@ex:nad-malate). Với succinate thì không có cách giúp nào như thế. Nó thiếu 50 kJ/mol, và đó là một hệ số 200 triệu.

**Còn thiếu gì.** Tất cả những gì sẽ làm cho nó thành một phép đo: loại tế bào, căn phòng trong tế bào, phương pháp và độ không đảm bảo. "Trong tế bào" là một cách nói chứ không phải là một địa chỉ. Các con số ở @ex:nad-real-ratio thì nêu tên căn phòng của mình, và chúng khác với con số này.
