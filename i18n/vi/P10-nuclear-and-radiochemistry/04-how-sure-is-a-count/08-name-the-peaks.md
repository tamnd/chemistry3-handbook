---
title: Gọi tên các đỉnh
source: content/P10-nuclear-and-radiochemistry/04-how-sure-is-a-count/08-name-the-peaks.md
source_hash: df3a67db
translator: agent:vi-2026-12
reviewed_by: ""
---

**Chưa có người nào làm thử.** Bài thực hành này diễn ra trên giấy. Bạn cần @fig:sur-soil, danh sách trong @fig:sur-lines và một cây bút chì. Không ai chạm vào đất.

## Bảy chữ cái {#sec:sur-seven-letters}

::: lab lab:sur-name-the-peaks (Gọi tên các đỉnh) {kind=data data=count-model}

Phổ trong @fig:sur-soil có bảy chữ cái. Đây là vị trí và diện tích của chúng, lấy như trong @ex:sur-peak-area.

| Đỉnh | Vị trí, keV | Diện tích |
| :-- | --: | --: |
| A | 352 | 1255 ± 64 |
| B | 511 | 728 ± 51 |
| C | 583 | 881 ± 49 |
| D | 609 | 1042 ± 50 |
| E | 662 | 578 ± 43 |
| F | 911 | 592 ± 36 |
| G | 1461 | 1466 ± 41 |

Những chỗ khác sau đây cũng đã được đo:

| Vị trí, keV | 239 | 295 | 338 | 861 | 969 | 1120 | 1764 | 2614 |
| :-- | --: | --: | --: | --: | --: | --: | --: | --: |
| Diện tích | 2870 | 847 | 623 | 95 | 299 | 201 | 152 | 265 |
| Độ không chắc | 80 | 63 | 59 | 30 | 30 | 26 | 15 | 17 |

1. *Ý đầu tiên.* Với mỗi chữ trong bảy chữ, hãy tìm một nuclit trong danh sách. Có một chữ không có nuclit nào. Chữ nào?
2. *Đòi bằng chứng.* Với mỗi cái tên, hãy tìm một vạch thứ hai của cùng nuclit. Nó có ở đó không, với diện tích lớn hơn ba lần độ không chắc?
3. *Kiểm tra một tỉ số.* Với chì-214, hãy chia hai diện tích cho nhau, và chia hai con số của danh sách cho nhau. Chúng có khớp đại khái không? Điều gì có thể làm tỉ số lệch đi?
4. *Đếm các điều kiện của bạn.* Những cái tên nào không có vạch thứ hai? Hãy viết ra điều kiện mà bạn cần cho chúng.
5. *Câu khó.* Với đỉnh B có hai câu trả lời khả dĩ. Thallium-208 có một vạch ở 510,8 keV không nằm trong danh sách của chúng ta, với 22,6 tia cho mỗi trăm phân rã. Và mỗi khi một positron gặp một electron, các tia 511,0 keV bay ra. Vị trí có phân xử được giữa hai câu ấy không? Diện tích thì sao?

:::

## So sánh {#sec:sur-letters-compare}

**Các tên.** A là chì-214, C là thallium-208, D là bismuth-214 (bitmut), E là caesium-137 (xesi), F là actinium-228 và G là kali-40. B không có mục nào trong danh sách.

**Các bằng chứng.** Chì-214 có vạch thứ hai ở 295 keV, thallium-208 ở 2614 keV, bismuth-214 ở 1120 và 1764 keV, và actinium-228 ở 969 keV. Mọi diện tích đều lớn hơn bảy lần độ không chắc của nó. Như vậy có bốn cái tên có bằng chứng.

**Tỉ số.** Với chì-214, các diện tích cho $1255/847 = 1{,}48 \pm 0{,}13$, còn danh sách cho $35{,}7/18{,}5 = 1{,}93$. Hai diện tích gần nhau quá. Một tinh thể nhìn các tia năng lượng thấp rõ hơn, nên vạch ở 295 keV trông lớn hơn thật. Một phòng thí nghiệm thật đo điều này bằng một mẫu chuẩn rồi chia nó đi. Trong mô hình của chúng tôi, chính chúng tôi đã đưa vào một sự giảm như thế.

**Các điều kiện.** Caesium-137 và kali-40 đứng mỗi thứ với một vạch. Điều kiện là: không thứ gì khác có thể nằm trong đất mà phóng ra tia ở 661,7 hay 1460,8 keV.

**Đỉnh B.** Hai vị trí cách nhau 0,2 keV, mà đỉnh rộng khoảng 2 keV. Vị trí không phân xử được. Diện tích thì nói được đôi điều. Thallium-208 có 85,0 tia ở 583 keV và 22,6 ở 510,8 keV. Từ đỉnh C, ta chờ khoảng $881 \times 22{,}6/85{,}0 = 234$ tiếng từ thallium ở 511 keV, hoặc nhiều hơn một ít, vì tinh thể nhìn năng lượng thấp hơn rõ hơn. Đỉnh ấy có 728. Vậy thallium là một phần của nó, và không thể là tất cả. Đỉnh được chia ra sao thì riêng phổ này không cho biết. *"Một phần là cái này, phần còn lại để ngỏ" là một câu trả lời trọn vẹn.*

Một chi tiết cho người kĩ tính. Sáu cái tên kể về bốn dòng họ. Chì-214 và bismuth-214 đến từ uranium (urani) theo lối qua radon (rađon). Thallium-208 và actinium-228 đến từ thorium (thori). Kali thì đã luôn ở đó. Chỉ có caesium là do con người tạo ra.

## Đổi một thứ {#sec:sur-letters-change}

Giả sử cùng mẫu đất ấy được đếm bằng một tinh thể sodium iodide, có các đỉnh rộng khoảng 80 keV. Chữ nào trong bảy chữ sẽ nhoè vào một chữ bên cạnh? Bạn vẫn gọi tên được nuclit nào với đôi chút tự tin?
