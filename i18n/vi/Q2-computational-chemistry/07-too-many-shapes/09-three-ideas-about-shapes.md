---
title: Ba ý nghĩ về hình dạng
source: content/Q2-computational-chemistry/07-too-many-shapes/09-three-ideas-about-shapes.md
source_hash: "355eedba"
translator: agent:vi-2026-12
reviewed_by: ""
---

Chúng tôi không tìm thấy nghiên cứu nào đếm xem bao nhiêu người học có những ý nghĩ này. Hãy coi chúng là những chỗ dễ sơ suất. Mỗi ý nghĩ đều có một điều đúng bên trong.

::: misconception mis:cnf-one-shape (Một phân tử có một hình dạng)
Một hình vẽ cho thấy một hình dạng, và màn hình sau một lần chạy cũng vậy. Trong bình, một mạch có nhiều hình dạng, và mỗi phân tử đổi hình dạng của chính nó suốt. Chỉ một phân tử cứng như nước hay benzene mới có một thung lũng duy nhất (@sec:cnf-shares).
:::

**Vậy nên làm gì?** Hãy đếm các liên kết quay được trước khi bắt đầu (@eq:cnf-count). Nếu câu trả lời không phải là một, bạn cần một danh sách.

::: misconception mis:cnf-lowest-is-all (Thung lũng thấp nhất là thứ có trong bình)
Hình dạng thấp nhất là hình dạng *riêng lẻ* phổ biến nhất. Điều đó không có nghĩa là phần lớn phân tử có nó. Trong butane ở 298 K, 40 phần trăm bị gập, và trong hexane, ba phần tư hoặc nhiều hơn không ở hình dạng duỗi thẳng (@sec:cnf-sixty, @sec:cnf-crowd).
:::

::: figure fig:cnf-lowest {fig=q2-07-error-lowest-is-all width=1}
Phần của hình dạng thấp nhất ở 298 K, cho bốn mạch từ butane đến heptane, với 2,76 kJ/mol cho mỗi chỗ gập và không có hình dạng nào có chỗ va. Hình dạng thấp nhất vẫn là thấp nhất, còn phần của nó thì giảm.
:::

**Vậy nên làm gì?** Hãy đổi danh sách thành các phần, và dùng trung bình của tính chất bạn cần trên mọi hình dạng có phần đáng kể.

::: misconception mis:cnf-optimizer-looks (Chương trình tối ưu hoá đi tìm hình dạng tốt nhất)
Một chương trình tối ưu hoá đi xuống dốc từ chỗ bạn đặt nó. Nó dừng ở thung lũng đầu tiên. Nó không nhìn thấy thung lũng nào khác. Trong 100 chỗ xuất phát của chúng tôi cho alanine, chỉ 24 kết thúc ở thung lũng thấp nhất tìm được theo cách này. Trường lực có hai thung lũng nằm thấp hơn hẳn, và không chỗ xuất phát nào kết thúc ở đó (@sec:cnf-one-start).
:::

::: figure fig:cnf-optimizer {fig=q2-07-error-optimizer-finds-lowest width=1}
Đường cong của butane với ba chỗ xuất phát và ba điểm kết thúc. Chỗ xuất phát quyết định, chứ không phải độ sâu của thung lũng.
:::

**Vậy nên làm gì?** Hãy xuất phát từ nhiều chỗ. Ghi lại bao nhiêu chỗ, và bạn đã tìm thấy cái tốt nhất bao nhiêu lần.
