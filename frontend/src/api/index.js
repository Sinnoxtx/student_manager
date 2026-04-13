import request from './request'

// 登录
export const login = (data) => request.post('/login/', data)

// 班级
export const getClass = () => request.get('/classes/')
export const addClass = (data) => request.post('/classes/', data)
export const editClass = (data) => request.put('/classes/', data)
export const delClass = (id) => request.delete('/classes/', { data: { id } })

// 学生
export const getStu = () => request.get('/student/')
export const addStu = (data) => request.post('/student/', data)
export const editStu = (data) => request.put('/student/', data)
export const delStu = (id) => request.delete('/student/', { data: { id } })