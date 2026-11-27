
select tbl1.student_id,min(tbl1.exam_id) exam_id,tbl1.score from exam_results tbl1 join (Select student_id,max(score) score from exam_results group by student_id
) tbl2 on tbl1.student_id = tbl2.student_id 
AND tbl1.score = tbl2.score group by tbl1.student_id,tbl1.score