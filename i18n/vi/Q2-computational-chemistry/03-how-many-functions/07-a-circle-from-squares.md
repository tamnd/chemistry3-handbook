---
title: Một hình tròn từ những ô vuông
source: content/Q2-computational-chemistry/03-how-many-functions/07-a-circle-from-squares.md
source_hash: "d4b78903"
translator: agent:vi-2026-12
reviewed_by: ""
---

**Một hoạt động trên giấy.** Bạn cần nửa giờ. Chưa có người nào làm thử nó cho chúng tôi, nhưng các ô vuông thì đã được một chương trình đếm.

## Câu hỏi

Một hình tròn được chép lại bằng các ô vuông, và các ô vuông cứ nhỏ dần. Có phải mọi con số của bản sao đều tiến đến con số của hình tròn không?

::: lab lab:bas-circle-from-squares (Hai con số của một hình tròn) {kind=activity materials=none}

Bạn cần giấy kẻ ô vuông 5 mm, compa, một cây bút chì và ba màu. Mũi compa rất nhọn. Hãy giữ nó trên mặt giấy, và gập compa lại khi không ai vẽ. Trẻ em dùng compa khi có người lớn ở bên cạnh.

**Vẽ.** Vẽ ba hình tròn bán kính 5 cm. Đặt tâm của hình thứ nhất và hình thứ ba vào chỗ hai nét kẻ cắt nhau. Với hình thứ hai, tâm hình tròn phải là tâm của một ô vuông 2 cm.

**Chép.** Phủ hình tròn thứ nhất bằng những ô vuông 5 cm, hình thứ hai bằng những ô vuông 2 cm, hình thứ ba bằng những ô vuông 1 cm. Một ô vuông thuộc về bản sao nếu tâm của nó nằm trong hình tròn. Tô màu những ô ấy.

**Đoán.** Diện tích của hình tròn là 78,5 cm², và viền của nó dài 31,4 cm. Trong bản sao cuối cùng, con số nào trong hai con số này sẽ tốt hơn?

**Đếm.** Với mỗi bản sao, viết ra diện tích và độ dài viền. Để đo viền, hãy đưa ngón tay đi quanh vùng đã tô màu và đếm mỗi cạnh ô vuông chỉ có màu ở một phía.

:::

::: figure fig:bas-lab {fig=q2-03-lab-circle-from-squares width=1}
Tờ giấy của @lab:bas-circle-from-squares: cùng một hình tròn, phủ bằng những ô vuông 5 cm, 2 cm và 1 cm. Phần tô màu để dành cho bạn.
:::

## So sánh

Hãy tự đếm trước đã. Đây là các con số của chúng tôi.

| Cạnh của ô vuông, cm | Số ô vuông | Diện tích, cm² | Viền, cm |
| --- | --- | --- | --- |
| 5 | 4 | 100 | 40 |
| 2 | 21 | 84 | 40 |
| 1 | 80 | 80 | 40 |
| 0,5 | 316 | 79,0 | 40 |
| 0,1 | 7860 | 78,6 | 40 |
| hình tròn |  | 78,5 | 31,4 |

Diện tích đứng yên ở giá trị đúng. Viền đứng yên ngay lập tức, và ở giá trị sai. Nó là 40 cm trong mọi bản sao, dù các ô vuông nhỏ đến đâu. Lí do rất dễ thấy: viền của bản sao chỉ chạy ngang và chạy dọc. Mọi bước sang phải cộng lại bằng bề rộng của hình tròn, 10 cm, dù có hai bước hay hai trăm bước. Mỗi hướng trong bốn hướng cho 10 cm.

Trong đó có hai bài học. Hai con số của cùng một bản sao có thể cư xử khác nhau, vậy hãy nhìn vào con số mà bạn cần. Và một con số không còn dời đi nữa thì đã đứng yên *trong loại bản sao này*. Nếu loại ấy không hợp với câu hỏi, nó đứng yên ở một giá trị sai. Trong @sec:bas-ladder-dipole, moment lưỡng cực đã làm đúng như vậy: nó dừng ở 1,98 D, vì phương pháp là HF.

**Hình ảnh này không phải là gì.** Các hàm của một phân tử không phải là ô vuông, và không ai đo viền ở đó. Bài này không giải thích kết quả nào của chương. Nó chỉ cho thấy rằng một chuyện như thế có thể xảy ra.
