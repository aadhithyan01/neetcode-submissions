-- Write your query below



select e.student_id, min(e.exam_id) exam_id, e.score from exam_results e join 
(Select student_id, max(score) s from exam_results e group by 1) e1 on 
e1.student_id =e.student_id and e.score = e1.s group by e.student_id, e.score