import client from "./client";
import type {
  Study,
  StudyListItem,
  StudyCreateRequest,
  StudyCommandResponse,
  StudySearchRequest,
  StudySearchResponse,
} from "../types/study";

export const fetchStudies = async (): Promise<StudyListItem[]> => {
  const { data } = await client.get("/studies");
  return data;
};

export const fetchStudy = async (id: number): Promise<Study> => {
  const { data } = await client.get(`/studies/${id}`);
  return data;
};

export const createStudy = async (
  body: StudyCreateRequest
): Promise<StudyCommandResponse> => {
  const { data } = await client.post("/studies", body);
  return data;
};

export const deleteStudy = async (
  id: number
): Promise<StudyCommandResponse> => {
  const { data } = await client.delete(`/studies/${id}`);
  return data;
};

export const updateOpenStatus = async (
  id: number,
  is_open: boolean
): Promise<StudyCommandResponse> => {
  const { data } = await client.patch(`/studies/${id}/open-status`, {
    is_open,
  });
  return data;
};

export const searchStudies = async (
  body: StudySearchRequest
): Promise<StudySearchResponse> => {
  const { data } = await client.post("/rag/search", body);
  return data;
};
