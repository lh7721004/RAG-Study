import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import {
  fetchStudies,
  fetchStudy,
  createStudy,
  deleteStudy,
  updateOpenStatus,
  searchStudies,
} from "../api/studies";
import type { StudyCreateRequest, StudySearchRequest } from "../types/study";

export const useStudies = () =>
  useQuery({
    queryKey: ["studies"],
    queryFn: fetchStudies,
  });

export const useStudy = (id: number) =>
  useQuery({
    queryKey: ["study", id],
    queryFn: () => fetchStudy(id),
    enabled: id > 0,
  });

export const useCreateStudy = () => {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (body: StudyCreateRequest) => createStudy(body),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["studies"] });
    },
  });
};

export const useDeleteStudy = () => {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: (id: number) => deleteStudy(id),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["studies"] });
    },
  });
};

export const useUpdateOpenStatus = () => {
  const queryClient = useQueryClient();
  return useMutation({
    mutationFn: ({ id, is_open }: { id: number; is_open: boolean }) =>
      updateOpenStatus(id, is_open),
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["studies"] });
    },
  });
};

export const useSearchStudies = () =>
  useMutation({
    mutationFn: (body: StudySearchRequest) => searchStudies(body),
  });
