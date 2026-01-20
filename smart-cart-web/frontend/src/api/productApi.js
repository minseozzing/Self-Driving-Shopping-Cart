import api from './index';

export const getProducts = async (params = {}) => {
  const response = await api.get('/products/', { params });
  return response.data;
};

export const getCategories = async () => {
  const response = await api.get('/products/categories');
  return response.data;
};

export const getProductDetail = async (productId) => {
  const response = await api.get(`/products/${productId}`);
  return response.data;
};
