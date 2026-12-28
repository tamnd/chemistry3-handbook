---
title: Ba ý nghĩ về các bộ hàm
source: content/Q2-computational-chemistry/03-how-many-functions/09-three-ideas-about-sets.md
source_hash: "cddb4457"
translator: agent:vi-2026-12
reviewed_by: ""
---

Chúng tôi không tìm được nghiên cứu nào đếm xem bao nhiêu người học có những ý nghĩ này. Hãy coi chúng là những chỗ dễ trượt chân. Ý nào cũng có một phần đúng.

::: misconception mis:bas-larger-nearer (Bộ hàm lớn hơn thì luôn gần giá trị đo được hơn)
Với một bộ hàm lớn hơn, năng lượng đến gần *điểm cuối của phương pháp* hơn. Điểm cuối này không nhất thiết là giá trị đo được. Moment lưỡng cực của nước tính bằng HF đi ngang qua giá trị đo được trên đường đi, rồi đứng yên ở phía bên kia (@sec:bas-ladder-dipole).
:::

**Vậy nên làm gì?** Hãy hỏi hai câu, câu này sau câu kia. Tôi còn cách điểm cuối của cái thang bao xa? Và điểm cuối ấy cách phép đo bao xa? Thêm hàm chỉ giúp cho câu thứ nhất.

::: misconception mis:bas-energy-settled (Khi năng lượng đã đứng yên thì mọi thứ đều đứng yên)
Năng lượng là một con số trong nhiều con số. Nó được tạo ra chủ yếu ở gần các hạt nhân, nơi mật độ cao. Moment lưỡng cực, phản ứng với một điện trường và lực hút giữa các phân tử thì được tạo ra ở mép của đám mây. Những phần ấy của đám mây chứa ít năng lượng, nên năng lượng không báo khi chúng sai (@sec:gue-what-energy-hides).
:::

::: figure fig:bas-energy-settled {fig=q2-03-error-energy-settled width=1}
Năng lượng của nước tính bằng HF và độ phân cực hoá của nó trong ba bộ hàm, tính theo phần của giá trị cuối mà chúng tôi có. Trong cc-pVDZ, năng lượng đã đạt 99,9 phần trăm của giá trị ấy, còn độ phân cực hoá đạt 60 phần trăm. Giá trị cuối lấy từ cc-pV5Z cho năng lượng và từ aug-cc-pVQZ cho độ phân cực hoá. Chúng tôi tự tính.
:::

**Vậy nên làm gì?** Hãy thử đúng con số có trong báo cáo của bạn.

::: misconception mis:bas-functions-orbitals (Các hàm của bộ hàm là các orbital của phân tử)
Nước có năm orbital đầy và 58 hàm trong cc-pVTZ. Các hàm là những mảnh, và mỗi orbital là một tổng trên cả 58 hàm (@eq:bas-sum). Một hàm không có electron và không có năng lượng riêng. Vài hàm trông giống orbital của một nguyên tử, đó là do người ta khéo chọn các mảnh, và không có gì hơn (@sec:bas-pieces).
:::

**Vậy nên làm gì?** Hãy nghĩ đến hộp dụng cụ và đến thứ được dựng bằng chúng. Một hộp khác dựng được gần như cùng một thứ.
